import Foundation

/// Current weather for one city, sourced from the Open-Meteo forecast API —
/// free, no API key, no registration. Only the decoding and WMO-code mapping
/// live here as pure logic so they stay unit-testable offline.
public struct WeatherCondition: Equatable, Sendable {
    public let temperatureC: Double
    public let weatherCode: Int

    public init(temperatureC: Double, weatherCode: Int) {
        self.temperatureC = temperatureC
        self.weatherCode = weatherCode
    }

    public var temperatureText: String {
        String(format: "%.0f°", temperatureC)
    }

    /// SF Symbol name for the menu bar, Touch Bar, and bottom bar.
    public var symbolName: String { WeatherCondition.symbol(for: weatherCode) }

    public var summary: String { WeatherCondition.describe(weatherCode) }

    public static func symbol(for code: Int) -> String {
        switch code {
        case 0: return "sun.max.fill"
        case 1: return "sun.max"
        case 2: return "cloud.sun.fill"
        case 3: return "cloud.fill"
        case 45, 48: return "cloud.fog.fill"
        case 51, 53, 55, 56, 57: return "cloud.drizzle.fill"
        case 61, 63, 65, 66, 67, 80, 81, 82: return "cloud.rain.fill"
        case 71, 73, 75, 77, 85, 86: return "cloud.snow.fill"
        case 95, 96, 99: return "cloud.bolt.rain.fill"
        default: return "cloud.fill"
        }
    }

    public static func describe(_ code: Int) -> String {
        switch code {
        case 0: return "Clear sky"
        case 1: return "Mainly clear"
        case 2: return "Partly cloudy"
        case 3: return "Overcast"
        case 45, 48: return "Fog"
        case 51, 53, 55: return "Drizzle"
        case 56, 57: return "Freezing drizzle"
        case 61, 63, 65: return "Rain"
        case 66, 67: return "Freezing rain"
        case 71, 73, 75: return "Snow"
        case 77: return "Snow grains"
        case 80, 81, 82: return "Rain showers"
        case 85, 86: return "Snow showers"
        case 95: return "Thunderstorm"
        case 96, 99: return "Thunderstorm with hail"
        default: return "Unknown"
        }
    }
}

public enum WeatherService {
    public struct APIError: Error, Equatable {
        public let message: String
    }

    /// Pure decoder — testable without network. Matches the Open-Meteo
    /// `current=temperature_2m,weather_code` response shape.
    public static func decode(data: Data) throws -> WeatherCondition {
        struct Response: Decodable {
            struct Current: Decodable {
                let temperature2m: Double
                let weatherCode: Int

                enum CodingKeys: String, CodingKey {
                    case temperature2m = "temperature_2m"
                    case weatherCode = "weather_code"
                }
            }
            let current: Current
        }
        let response = try JSONDecoder().decode(Response.self, from: data)
        return WeatherCondition(
            temperatureC: response.current.temperature2m,
            weatherCode: response.current.weatherCode
        )
    }

    public static func endpoint(latitude: Double, longitude: Double) -> URL? {
        var components = URLComponents(string: "https://api.open-meteo.com/v1/forecast")
        components?.queryItems = [
            URLQueryItem(name: "latitude", value: String(latitude)),
            URLQueryItem(name: "longitude", value: String(longitude)),
            URLQueryItem(name: "current", value: "temperature_2m,weather_code"),
        ]
        return components?.url
    }

    /// One-shot current-weather fetch. Callers own cancellation/racing.
    public static func fetch(
        latitude: Double,
        longitude: Double,
        session: URLSession = .shared
    ) async throws -> WeatherCondition {
        guard let url = endpoint(latitude: latitude, longitude: longitude) else {
            throw APIError(message: "invalid coordinates")
        }
        let (data, _) = try await session.data(from: url)
        return try decode(data: data)
    }
}
