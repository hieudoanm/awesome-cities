import AppKit

@MainActor
public final class CityStore {
    public private(set) var cities: [City]
    public private(set) var countries: [CountryRecord]
    public let resourceURL: URL
    public let countriesURL: URL
    public let loadError: String?
    public let countriesLoadError: String?

    /// Production entry point. The app bundle is preferred; the source-tree
    /// fallback keeps `swift run` and local development useful before bundling.
    public init(resourceURL: URL? = nil, countriesURL: URL? = nil) {
        let root = resourceURL ?? Self.defaultResourceURL()
        let countriesPath = countriesURL ?? Self.defaultCountriesURL()
        self.resourceURL = root
        self.countriesURL = countriesPath

        do {
            countries = try CountriesCSV.decode(Data(contentsOf: countriesPath))
            countriesLoadError = nil
        } catch {
            countries = []
            countriesLoadError = "Could not load countries.csv: \(error.localizedDescription)"
        }

        do {
            let manifestURL = root.appendingPathComponent("manifest.json")
            let data = try Data(contentsOf: manifestURL)
            let decoded = try Self.decodeCities(from: data)
            guard !decoded.isEmpty else {
                throw CityStoreError.emptyManifest
            }
            cities = Self.merge(decoded, with: countries)
            loadError = nil
        } catch {
            cities = []
            loadError = "Could not load capital artwork manifest: \(error.localizedDescription)"
        }
    }

    /// Fixture entry point for tests and previews.
    public init(
        cities: [City],
        resourceURL: URL? = nil,
        countriesURL: URL? = nil,
        countries: [CountryRecord] = []
    ) {
        self.cities = cities
        self.resourceURL = resourceURL ?? Self.defaultResourceURL()
        self.countriesURL = countriesURL ?? Self.defaultCountriesURL()
        self.countries = countries
        loadError = cities.isEmpty ? "No capital cities were supplied" : nil
        countriesLoadError = nil
    }

    public static func decodeCities(from data: Data) throws -> [City] {
        try JSONDecoder().decode(CityManifest.self, from: data).capitals
    }

    /// countries.csv is the metadata source of truth. The art manifest remains
    /// the source for image filenames and scene metadata; records are joined by
    /// exact country+capital pair so a mismatched row cannot attach to artwork.
    public static func merge(_ decodedCities: [City], with records: [CountryRecord]) -> [City] {
        let lookup = Dictionary(uniqueKeysWithValues: records.map { ($0.capitalKey, $0) })
        return decodedCities.map { city in
            let key = "\(city.country)\n\(city.capital)".lowercased()
            guard let record = lookup[key] else { return city }
            return City(
                country: city.country,
                capital: city.capital,
                file: city.file,
                environment: city.environment,
                continent: record.continent,
                region: record.region,
                code: record.code,
                lat: city.lat,
                lon: city.lon,
                timezone: city.timezone,
                vehicles: city.vehicles,
                water: city.water,
                isCapital: city.isCapital
            )
        }
    }

    public static func defaultResourceURL(fileManager: FileManager = .default) -> URL {
        if let bundleRoot = Bundle.main.resourceURL?
            .appendingPathComponent("cities", isDirectory: true),
           fileManager.fileExists(
               atPath: bundleRoot.appendingPathComponent("manifest.json").path
           )
        {
            return bundleRoot
        }
        return sourcePackagesURL(fileManager: fileManager)
            .appendingPathComponent("assets", isDirectory: true)
            .appendingPathComponent("arts", isDirectory: true)
            .appendingPathComponent("sprites", isDirectory: true)
            .appendingPathComponent("cities", isDirectory: true)
            .standardizedFileURL
    }

    public static func defaultCountriesURL(fileManager: FileManager = .default) -> URL {
        if let bundleURL = Bundle.main.resourceURL?
            .appendingPathComponent("countries.csv"),
           fileManager.fileExists(atPath: bundleURL.path)
        {
            return bundleURL
        }
        return sourcePackagesURL(fileManager: fileManager)
            .appendingPathComponent("data", isDirectory: true)
            .appendingPathComponent("csv", isDirectory: true)
            .appendingPathComponent("countries.csv")
            .standardizedFileURL
    }

    private static func sourcePackagesURL(fileManager _: FileManager) -> URL {
        // Sources/AwesomeCitiesCore/CityStore.swift → macos. Four additional levels
        // up from macos is packages/, where data and generated art live.
        var packagesURL = URL(fileURLWithPath: #filePath)
            .deletingLastPathComponent()
            .deletingLastPathComponent()
            .deletingLastPathComponent()
        for _ in 0 ..< 4 {
            packagesURL.deleteLastPathComponent()
        }
        return packagesURL
    }

    public func imageURL(for city: City) -> URL {
        resourceURL.appendingPathComponent(city.file)
    }

    public func image(for city: City) -> NSImage? {
        NSImage(contentsOf: imageURL(for: city))
    }

    public func missingImageFiles(fileManager: FileManager = .default) -> [String] {
        cities.map(\.file).filter {
            !fileManager.fileExists(atPath: resourceURL.appendingPathComponent($0).path)
        }
    }
}

enum CityStoreError: LocalizedError {
    case emptyManifest

    var errorDescription: String? {
        switch self {
        case .emptyManifest:
            "manifest.json contains no capitals"
        }
    }
}
