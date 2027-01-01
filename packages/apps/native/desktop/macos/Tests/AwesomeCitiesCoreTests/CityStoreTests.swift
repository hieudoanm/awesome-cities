@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class CityStoreTests: XCTestCase {
    func testDecodeCitiesReadsManifestEntries() throws {
        let json = """
        {
          "width": 180,
          "height": 60,
          "count": 2,
          "capitals": [
            {"country":"France","capital":"Paris","file":"paris.png","environment":"river"},
            {"country":"Japan","capital":"Tokyo","file":"tokyo.png","environment":"urban"}
          ]
        }
        """
        let cities = try CityStore.decodeCities(from: Data(json.utf8))
        XCTAssertEqual(cities.count, 2)
        XCTAssertEqual(cities[0].displayName, "Paris — France")
        XCTAssertEqual(cities[1].file, "tokyo.png")
    }

    func testStoreLoadsManifestAndImagesFromResourceDirectory() throws {
        let root = try makeFixtureDirectory()
        try writeManifest(count: 1, to: root)
        let png = try XCTUnwrap(Data(base64Encoded: Self.onePixelPNGBase64))
        try png.write(to: root.appendingPathComponent("paris.png"))

        let store = CityStore(resourceURL: root)
        XCTAssertNil(store.loadError)
        XCTAssertEqual(store.cities.count, 1)
        XCTAssertNotNil(store.image(for: store.cities[0]))
        XCTAssertTrue(store.missingImageFiles().isEmpty)
    }

    func testMissingManifestProducesLoadError() throws {
        let root = try makeFixtureDirectory()
        let store = CityStore(resourceURL: root)
        XCTAssertNotNil(store.loadError)
        XCTAssertTrue(store.cities.isEmpty)
    }

    func testSourceTreeFallbackFindsGeneratedCapitalCorpus() {
        let store = CityStore()
        XCTAssertNil(store.loadError)
        XCTAssertEqual(store.cities.count, 1024)
        XCTAssertEqual(store.countries.count, 195)
        XCTAssertTrue(store.missingImageFiles().isEmpty)
        XCTAssertTrue(store.cities.allSatisfy { !$0.continent.isEmpty && $0.continent != "Unspecified" })
        XCTAssertTrue(store.cities.allSatisfy { $0.code.count == 2 })
    }


    func testMergeUsesCountriesCSVAsContinentAndCodeSource() {
        let city = City(country: "France", capital: "Paris", file: "paris.png", environment: "river", continent: "Wrong", code: "")
        let record = CountryRecord(id: "france", name: "France", code: "FR", capital: "Paris", continent: "Europe")
        let merged = CityStore.merge([city], with: [record])
        XCTAssertEqual(merged[0].continent, "Europe")
        XCTAssertEqual(merged[0].code, "FR")
    }

    private func writeManifest(count: Int, to root: URL) throws {
        let entries = (0 ..< count).map { index in
            """
            {"country":"Country \(index)","capital":"Capital \(index)","file":"paris.png","environment":"urban"}
            """
        }.joined(separator: ",")
        let json = "{\"width\":180,\"height\":60,\"count\":\(count),\"capitals\":[\(entries)]}"
        try Data(json.utf8).write(to: root.appendingPathComponent("manifest.json"))
    }

    private func makeFixtureDirectory() throws -> URL {
        let url = FileManager.default.temporaryDirectory
            .appendingPathComponent("AwesomeCitiesTests")
            .appendingPathComponent(UUID().uuidString)
        try FileManager.default.createDirectory(at: url, withIntermediateDirectories: true)
        return url
    }

    private static let onePixelPNGBase64 =
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
}
