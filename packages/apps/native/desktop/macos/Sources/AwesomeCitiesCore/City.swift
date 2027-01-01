import Foundation

public struct City: Decodable, Equatable, Hashable, Identifiable, Sendable {
    public let country: String
    public let capital: String
    public let file: String
    public let environment: String
    public let continent: String
    public let region: String
    public let code: String
    public let lat: Double?
    public let lon: Double?
    public let timezone: String?
    public let vehicles: [String]
    public let water: Bool
    public let isCapital: Bool

    public init(
        country: String,
        capital: String,
        file: String,
        environment: String,
        continent: String = "Unspecified",
        region: String = "",
        code: String = "",
        lat: Double? = nil,
        lon: Double? = nil,
        timezone: String? = nil,
        vehicles: [String] = [],
        water: Bool = false,
        isCapital: Bool = false
    ) {
        self.country = country
        self.capital = capital
        self.file = file
        self.environment = environment
        self.continent = continent
        self.region = region
        self.code = code
        self.lat = lat
        self.lon = lon
        self.timezone = timezone
        self.vehicles = vehicles
        self.water = water
        self.isCapital = isCapital
    }

    public var id: String { file }

    public var displayName: String {
        "\(capital) — \(country)"
    }

    public var accessibilitySummary: String {
        "\(capital), capital of \(country), \(continent)"
    }

    enum CodingKeys: String, CodingKey {
        case country
        case capital
        case file
        case environment
        case continent
        case region
        case code
        case lat
        case lon
        case timezone
        case vehicles
        case water
        case isCapital = "is_capital"
    }

    public init(from decoder: Decoder) throws {
        let container = try decoder.container(keyedBy: CodingKeys.self)
        country = try container.decode(String.self, forKey: .country)
        capital = try container.decode(String.self, forKey: .capital)
        file = try container.decode(String.self, forKey: .file)
        environment = try container.decode(String.self, forKey: .environment)
        continent = try container.decodeIfPresent(String.self, forKey: .continent) ?? "Unspecified"
        region = try container.decodeIfPresent(String.self, forKey: .region) ?? ""
        code = try container.decodeIfPresent(String.self, forKey: .code) ?? ""
        lat = try container.decodeIfPresent(Double.self, forKey: .lat)
        lon = try container.decodeIfPresent(Double.self, forKey: .lon)
        timezone = try container.decodeIfPresent(String.self, forKey: .timezone)
        vehicles = try container.decodeIfPresent([String].self, forKey: .vehicles) ?? []
        water = try container.decodeIfPresent(Bool.self, forKey: .water) ?? false
        isCapital = try container.decodeIfPresent(Bool.self, forKey: .isCapital) ?? false
    }
}

struct CityManifest: Decodable {
    let width: Int?
    let height: Int?
    let count: Int?
    let capitals: [City]
}
