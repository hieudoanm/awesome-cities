import Foundation

/// Search/filter predicate shared by the city picker window and its tests.
/// Matching is case- and diacritic-insensitive, and every whitespace-separated
/// search term must appear in the city metadata.
public enum CityPickerFilter {
    public static func indices(
        cities: [City],
        query: String,
        continent: String?,
        region: String? = nil,
        country: String? = nil
    ) -> [Int] {
        cities.indices.filter { index in
            let city = cities[index]
            if let continent, city.continent != continent {
                return false
            }
            if let region, city.region != region {
                return false
            }
            if let country, city.country != country {
                return false
            }
            return matches(city, query: query)
        }
    }

    public static func regions(cities: [City], continent: String?) -> [String] {
        let regions = cities.compactMap { city -> String? in
            guard continent == nil || city.continent == continent else { return nil }
            return city.region.isEmpty ? nil : city.region
        }
        return Array(Set(regions)).sorted()
    }

    public static func countries(
        cities: [City],
        continent: String?,
        region: String? = nil
    ) -> [String] {
        let countries = cities.compactMap { city -> String? in
            guard continent == nil || city.continent == continent else { return nil }
            guard region == nil || city.region == region else { return nil }
            return city.country.isEmpty ? nil : city.country
        }
        return Array(Set(countries)).sorted()
    }

    public static func matches(_ city: City, query: String) -> Bool {
        let terms = normalized(query).split(separator: " ")
        guard !terms.isEmpty else { return true }
        let metadata = normalized(
            "\(city.capital) \(city.country) \(city.continent) \(city.region) \(city.code) \(city.file)"
        )
        return terms.allSatisfy { metadata.contains($0) }
    }

    private static func normalized(_ value: String) -> String {
        value.folding(
            options: [.caseInsensitive, .diacriticInsensitive],
            locale: .current
        )
    }
}
