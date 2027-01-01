import Foundation

public struct City: Decodable, Equatable, Hashable, Identifiable, Sendable {
    public let country: String
    public let capital: String
    public let file: String
    public let environment: String
    public let continent: String
    public let code: String

    public init(
        country: String,
        capital: String,
        file: String,
        environment: String,
        continent: String = "Unspecified",
        code: String = ""
    ) {
        self.country = country
        self.capital = capital
        self.file = file
        self.environment = environment
        self.continent = continent
        self.code = code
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
        case code
    }

    public init(from decoder: Decoder) throws {
        let container = try decoder.container(keyedBy: CodingKeys.self)
        country = try container.decode(String.self, forKey: .country)
        capital = try container.decode(String.self, forKey: .capital)
        file = try container.decode(String.self, forKey: .file)
        environment = try container.decode(String.self, forKey: .environment)
        continent = try container.decodeIfPresent(String.self, forKey: .continent) ?? "Unspecified"
        code = try container.decodeIfPresent(String.self, forKey: .code) ?? ""
    }
}

struct CityManifest: Decodable {
    let width: Int?
    let height: Int?
    let count: Int?
    let capitals: [City]
}
