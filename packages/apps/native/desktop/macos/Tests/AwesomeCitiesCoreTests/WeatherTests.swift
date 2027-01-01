import XCTest
@testable import AwesomeCitiesCore

final class WeatherTests: XCTestCase {
    func testDecodeOpenMeteoResponse() throws {
        let json = """
        {
          "latitude": 21.0,
          "longitude": 105.875,
          "current": {
            "time": "2027-01-01T14:00",
            "interval": 900,
            "temperature_2m": 28.4,
            "weather_code": 2
          },
          "current_units": {
            "temperature_2m": "°C",
            "weather_code": "wmo code"
          }
        }
        """.data(using: .utf8)!
        let condition = try WeatherService.decode(data: json)
        XCTAssertEqual(condition.temperatureC, 28.4, accuracy: 0.001)
        XCTAssertEqual(condition.weatherCode, 2)
        XCTAssertEqual(condition.temperatureText, "28°")
        XCTAssertEqual(condition.symbolName, "cloud.sun.fill")
        XCTAssertEqual(condition.summary, "Partly cloudy")
    }

    func testWMOMappingCoversAllFamilies() {
        XCTAssertEqual(WeatherCondition.symbol(for: 0), "sun.max.fill")
        XCTAssertEqual(WeatherCondition.symbol(for: 45), "cloud.fog.fill")
        XCTAssertEqual(WeatherCondition.symbol(for: 61), "cloud.rain.fill")
        XCTAssertEqual(WeatherCondition.symbol(for: 71), "cloud.snow.fill")
        XCTAssertEqual(WeatherCondition.symbol(for: 95), "cloud.bolt.rain.fill")
        XCTAssertFalse(WeatherCondition.describe(99).isEmpty)
    }

    func testEndpointCarriesCoordinatesAndCurrentFields() throws {
        let url = try XCTUnwrap(WeatherService.endpoint(latitude: 21.0278, longitude: 105.8342))
        let text = url.absoluteString
        XCTAssertTrue(text.contains("latitude=21.0278"))
        XCTAssertTrue(text.contains("longitude=105.8342"))
        XCTAssertTrue(text.contains("current=temperature_2m"))
    }
}
