import XCTest
@testable import AwesomeCitiesCore

@MainActor
final class PinnedCitiesTests: XCTestCase {
    private func fixture(
        _ name: String, zone: String?
    ) -> City {
        City(
            country: "X", capital: name, file: "\(name.lowercased()).png",
            environment: "plains", timezone: zone
        )
    }

    private func makePins() -> PinnedCities {
        PinnedCities(
            userDefaults: UserDefaults(
                suiteName: "PinnedCitiesTests.\(UUID().uuidString)"
            )!
        )
    }

    func testToggleCapsAtThree() {
        let pins = makePins()
        let cities = (1...5).map { fixture("City\($0)", zone: "UTC") }
        for city in cities.prefix(3) {
            XCTAssertTrue(pins.toggle(city))
        }
        XCTAssertEqual(pins.files.count, 3)
        // fourth pin is refused silently
        XCTAssertFalse(pins.toggle(cities[3]))
        XCTAssertEqual(pins.files.count, 3)
        // unpinning frees capacity
        XCTAssertFalse(pins.toggle(cities[0]))
        XCTAssertEqual(pins.files.count, 2)
        XCTAssertTrue(pins.toggle(cities[3]))
    }

    func testPinsPersistAcrossInstances() {
        let defaults = UserDefaults(suiteName: "PinnedCitiesTests.\(UUID().uuidString)")!
        let city = fixture("Hanoi", zone: "Asia/Ho_Chi_Minh")
        let first = PinnedCities(userDefaults: defaults)
        first.toggle(city)
        let second = PinnedCities(userDefaults: defaults)
        XCTAssertTrue(second.isPinned(city))
    }

    func testOrderingIsWestToEastByCurrentOffset() {
        // winter instant: London UTC+0, Hanoi UTC+7, New York UTC-5
        let winter = Date(timeIntervalSince1970: 1_736_944_200) // 2025-01-15
        let london = fixture("London", zone: "Europe/London")
        let hanoi = fixture("Hanoi", zone: "Asia/Ho_Chi_Minh")
        let newYork = fixture("New York", zone: "America/New_York")
        let ordered = PinnedCities.timezoneOrdered([hanoi, london, newYork], at: winter)
        XCTAssertEqual(ordered.map(\.capital), ["New York", "London", "Hanoi"])
    }

    func testOrderingFollowsDST() {
        // summer instant: London UTC+1 — still west of UTC+7, but the offset
        // must move, proving the sort reads the zone at the date
        let summer = Date(timeIntervalSince1970: 1_752_508_800) // 2025-07-15
        let london = fixture("London", zone: "Europe/London")
        XCTAssertEqual(PinnedCities.utcOffsetMinutes(london, at: summer), 60)
        let winter = Date(timeIntervalSince1970: 1_736_944_200)
        XCTAssertEqual(PinnedCities.utcOffsetMinutes(london, at: winter), 0)
    }

    func testUnknownZonesSinkToTheEnd() {
        let zoned = fixture("Paris", zone: "Europe/Paris")
        let unzoned = fixture("Nowhere", zone: nil)
        let bogus = fixture("Bogus", zone: "Not/AZone")
        let ordered = PinnedCities.timezoneOrdered([unzoned, bogus, zoned])
        XCTAssertEqual(ordered.first?.capital, "Paris")
        XCTAssertEqual(ordered.count, 3)
    }

    func testOrderedCitiesResolvesPinsAgainstCorpus() {
        let pins = makePins()
        let london = fixture("London", zone: "Europe/London")
        let hanoi = fixture("Hanoi", zone: "Asia/Ho_Chi_Minh")
        pins.toggle(hanoi)
        pins.toggle(london)
        let winter = Date(timeIntervalSince1970: 1_736_944_200)
        let ordered = pins.orderedCities(from: [london, hanoi], at: winter)
        XCTAssertEqual(ordered.map(\.capital), ["London", "Hanoi"])
    }
}
