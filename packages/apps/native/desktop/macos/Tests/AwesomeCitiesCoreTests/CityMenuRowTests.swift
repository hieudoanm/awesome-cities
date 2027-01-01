import XCTest
@testable import AwesomeCitiesCore

@MainActor
final class CityMenuRowTests: XCTestCase {
    private let winter = Date(timeIntervalSince1970: 1_736_944_200) // 2025-01-15 12:30 UTC

    private func city(_ name: String, zone: String?) -> City {
        City(
            country: "X", capital: name, file: "\(name.lowercased()).png",
            environment: "plains", timezone: zone
        )
    }

    func testDetailTextIsTimeThenTemperature() {
        let london = city("London", zone: "Europe/London")
        let weather = WeatherCondition(temperatureC: 18.4, weatherCode: 1)
        XCTAssertEqual(
            CityMenuRowView.detailText(city: london, weather: weather, now: winter),
            "12:30 · 18°"
        )
    }

    func testDetailTextDropsMissingPiecesCleanly() {
        let london = city("London", zone: "Europe/London")
        XCTAssertEqual(
            CityMenuRowView.detailText(city: london, weather: nil, now: winter),
            "12:30"
        )
        let unzoned = city("Nowhere", zone: nil)
        let weather = WeatherCondition(temperatureC: 18.4, weatherCode: 1)
        XCTAssertEqual(
            CityMenuRowView.detailText(city: unzoned, weather: weather, now: winter),
            "18°"
        )
        XCTAssertEqual(
            CityMenuRowView.detailText(city: unzoned, weather: nil, now: winter),
            ""
        )
    }

    func testRowViewRendersNameLeftDetailRight() {
        let hanoi = city("Hanoi", zone: "Asia/Ho_Chi_Minh")
        let weather = WeatherCondition(temperatureC: 28.4, weatherCode: 2)
        let row = CityMenuRowView(city: hanoi, weather: weather)
        XCTAssertEqual(row.testNameText, "Hanoi")
        XCTAssertTrue(row.testDetailText.contains("28°"))
        XCTAssertTrue(row.testDetailText.contains(":"))
    }

    func testDetailReflectsCityTimezone() {
        // HCMC is UTC+7 — 12:30 UTC reads 19:30 there
        let hcmc = city("HCMC", zone: "Asia/Ho_Chi_Minh")
        XCTAssertEqual(
            CityMenuRowView.detailText(city: hcmc, weather: nil, now: winter),
            "19:30"
        )
    }
}
