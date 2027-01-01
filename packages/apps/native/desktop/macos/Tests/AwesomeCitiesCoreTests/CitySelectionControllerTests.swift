@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class CitySelectionControllerTests: XCTestCase {
    func testNavigationWrapsAndNotifies() {
        var changes = 0
        let selection = makeSelection()
        selection.onChange = { changes += 1 }

        selection.move(by: -1)
        XCTAssertEqual(selection.selectedIndex, 2)
        selection.move(by: 1)
        XCTAssertEqual(selection.selectedIndex, 0)
        XCTAssertEqual(changes, 2)
        XCTAssertEqual(selection.positionText, "1 of 3")
    }

    func testContinentFilterScopesVisibleCitiesAndNavigation() {
        let selection = makeSelection()
        selection.selectContinent("Europe")

        XCTAssertEqual(selection.visibleCities.map(\.capital), ["London", "Paris"])
        XCTAssertEqual(selection.positionText, "1 of 2")
        selection.move(by: 1)
        XCTAssertEqual(selection.selectedCity?.capital, "Paris")
        selection.move(by: 1)
        XCTAssertEqual(selection.selectedCity?.capital, "London")
    }

    func testSelectingCityOutsideContinentSwitchesToThatContinent() {
        let selection = makeSelection()
        selection.selectContinent("Europe")
        selection.select(index: 2)

        XCTAssertEqual(selection.selectedContinent, "Asia")
        XCTAssertEqual(selection.visibleCities.map(\.capital), ["Tokyo"])
        XCTAssertEqual(selection.positionText, "1 of 1")
    }

    func testSelectionPersistsAndRestoresCapitalFile() {
        let defaults = makeDefaults()
        let first = makeSelection(userDefaults: defaults)
        first.select(index: 1)

        let second = makeSelection(userDefaults: defaults)
        XCTAssertEqual(second.selectedIndex, 1)
        XCTAssertEqual(second.selectedCity?.capital, "Paris")
    }

    func testSelectRandomUsesInjectedIndexAndAvoidsCurrentSelection() {
        let selection = makeSelection(randomIndexProvider: { _ in 0 })
        selection.selectRandom()
        XCTAssertEqual(selection.selectedIndex, 1)
    }

    func testEmptySelectionIsSafe() {
        let selection = CitySelectionController(
            cities: [],
            userDefaults: makeDefaults(),
            randomIndexProvider: { _ in 0 }
        )
        selection.move(by: 1)
        selection.selectRandom()
        selection.select(index: 0)
        selection.selectContinent("Europe")
        XCTAssertNil(selection.selectedCity)
        XCTAssertEqual(selection.positionText, "0 of 0")
    }

    private func makeSelection(
        userDefaults: UserDefaults? = nil,
        randomIndexProvider: @escaping (Int) -> Int = { _ in 0 }
    ) -> CitySelectionController {
        CitySelectionController(
            cities: sampleCities(),
            userDefaults: userDefaults ?? makeDefaults(),
            defaultsKey: "test-selected-city",
            continentDefaultsKey: "test-selected-continent",
            randomIndexProvider: randomIndexProvider
        )
    }

    private func sampleCities() -> [City] {
        [
            City(country: "United Kingdom", capital: "London", file: "london.png", environment: "river", continent: "Europe"),
            City(country: "France", capital: "Paris", file: "paris.png", environment: "river", continent: "Europe"),
            City(country: "Japan", capital: "Tokyo", file: "tokyo.png", environment: "urban", continent: "Asia"),
        ]
    }

    private func makeDefaults() -> UserDefaults {
        let suiteName = "AwesomeCitiesTests.\(UUID().uuidString)"
        return UserDefaults(suiteName: suiteName)!
    }
}
