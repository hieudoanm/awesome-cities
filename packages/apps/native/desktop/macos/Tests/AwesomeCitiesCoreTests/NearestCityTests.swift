import XCTest
@testable import AwesomeCitiesCore

final class NearestCityTests: XCTestCase {
    private func city(_ name: String, _ lat: Double, _ lon: Double) -> City {
        City(
            country: "Testland",
            capital: name,
            file: "\(name.lowercased()).png",
            environment: "river",
            lat: lat,
            lon: lon
        )
    }

    func testHaversineKnownDistance() {
        // Paris (48.8566, 2.3522) to London (51.5074, -0.1278) ≈ 343 km.
        let km = NearestCity.haversineKm(lat1: 48.8566, lon1: 2.3522, lat2: 51.5074, lon2: -0.1278)
        XCTAssertEqual(km, 343, accuracy: 5)
    }

    func testHaversineSamePointIsZero() {
        XCTAssertEqual(
            NearestCity.haversineKm(lat1: 21.0278, lon1: 105.8342, lat2: 21.0278, lon2: 105.8342),
            0,
            accuracy: 0.0001
        )
    }

    func testNearestPicksClosestWithCoordinates() {
        let cities = [
            city("hanoi", 21.0278, 105.8342),
            city("bangkok", 13.7563, 100.5018),
            city("london", 51.5074, -0.1278),
        ]
        // A fix in Ho Chi Minh City (10.8231, 106.6297) — Bangkok is closer
        // than Hanoi (740 km vs 1130 km).
        let result = NearestCity.nearest(toLatitude: 10.8231, longitude: 106.6297, in: cities)
        XCTAssertEqual(result?.city.capital, "bangkok")
        XCTAssertEqual(result?.index, 1)
        XCTAssertEqual(result?.distanceKm ?? 0, 740, accuracy: 30)
    }

    func testNearestSkipsCitiesWithoutCoordinates() {
        let noCoords = City(country: "Nowhere", capital: "nowhere", file: "x.png", environment: "river")
        let cities = [noCoords, city("hanoi", 21.0278, 105.8342)]
        let result = NearestCity.nearest(toLatitude: 21.0, longitude: 105.8, in: cities)
        XCTAssertEqual(result?.city.capital, "hanoi")
    }

    func testNearestReturnsNilWhenNoCoordinatesExist() {
        let noCoords = City(country: "Nowhere", capital: "nowhere", file: "x.png", environment: "river")
        XCTAssertNil(NearestCity.nearest(toLatitude: 0, longitude: 0, in: [noCoords]))
        XCTAssertNil(NearestCity.nearest(toLatitude: 0, longitude: 0, in: []))
    }
}
