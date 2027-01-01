import Foundation

@MainActor
public final class CitySelectionController {
    public static let defaultDefaultsKey = "awesome-cities.selected-city-file"
    public static let defaultContinentDefaultsKey = "awesome-cities.selected-continent"
    public static let continentOrder = [
        "Europe",
        "Asia",
        "Africa",
        "North America",
        "South America",
        "Oceania",
    ]

    public let cities: [City]
    public private(set) var selectedIndex = 0
    public private(set) var selectedContinent: String?
    public var onChange: (() -> Void)?

    private let userDefaults: UserDefaults
    private let defaultsKey: String
    private let continentDefaultsKey: String
    private let randomIndexProvider: (Int) -> Int

    public init(
        cities: [City],
        userDefaults: UserDefaults = .standard,
        defaultsKey: String = CitySelectionController.defaultDefaultsKey,
        continentDefaultsKey: String = CitySelectionController.defaultContinentDefaultsKey,
        randomIndexProvider: @escaping (Int) -> Int = { count in
            Int.random(in: 0 ..< max(1, count))
        }
    ) {
        self.cities = cities
        self.userDefaults = userDefaults
        self.defaultsKey = defaultsKey
        self.continentDefaultsKey = continentDefaultsKey
        self.randomIndexProvider = randomIndexProvider

        if let savedFile = userDefaults.string(forKey: defaultsKey),
           let savedIndex = cities.firstIndex(where: { $0.file == savedFile })
        {
            selectedIndex = savedIndex
        }
        if let savedContinent = userDefaults.string(forKey: continentDefaultsKey),
           availableContinents.contains(savedContinent)
        {
            selectedContinent = savedContinent
        }
        if let selectedCity,
           let selectedContinent,
           selectedCity.continent != selectedContinent,
           let firstVisible = visibleCityIndices.first
        {
            selectedIndex = firstVisible
        }
    }

    public var availableContinents: [String] {
        let present = Set(cities.map(\.continent))
        let ordered = Self.continentOrder.filter { present.contains($0) }
        let unknown = present.subtracting(Self.continentOrder).sorted()
        return ordered + unknown
    }

    public var selectedCity: City? {
        guard cities.indices.contains(selectedIndex) else { return nil }
        return cities[selectedIndex]
    }

    public var visibleCityIndices: [Int] {
        guard let selectedContinent else { return Array(cities.indices) }
        return cities.indices.filter { cities[$0].continent == selectedContinent }
    }

    public var visibleCities: [City] {
        visibleCityIndices.map { cities[$0] }
    }

    public var selectedVisiblePosition: Int? {
        visibleCityIndices.firstIndex(of: selectedIndex)
    }

    public var positionText: String {
        let visible = visibleCityIndices
        guard !visible.isEmpty,
              let position = visible.firstIndex(of: selectedIndex)
        else { return "0 of 0" }
        return "\(position + 1) of \(visible.count)"
    }

    public func selectContinent(_ continent: String?) {
        let normalized = continent.flatMap { availableContinents.contains($0) ? $0 : nil }
        guard normalized != selectedContinent else { return }
        selectedContinent = normalized
        persistContinent()
        if let firstVisible = visibleCityIndices.first,
           !visibleCityIndices.contains(selectedIndex)
        {
            selectedIndex = firstVisible
            persistSelection()
        }
        onChange?()
    }

    public func select(index: Int) {
        guard cities.indices.contains(index) else { return }
        let city = cities[index]
        if selectedContinent != nil, city.continent != selectedContinent {
            selectedContinent = city.continent
            persistContinent()
        }
        guard index != selectedIndex else {
            onChange?()
            return
        }
        selectedIndex = index
        persistSelection()
        onChange?()
    }

    public func selectVisibleIndex(_ visibleIndex: Int) {
        let visible = visibleCityIndices
        guard visible.indices.contains(visibleIndex) else { return }
        select(index: visible[visibleIndex])
    }

    public func select(file: String) {
        guard let index = cities.firstIndex(where: { $0.file == file }) else { return }
        select(index: index)
    }

    public func move(by offset: Int) {
        let visible = visibleCityIndices
        guard !visible.isEmpty else { return }
        let currentPosition = visible.firstIndex(of: selectedIndex) ?? 0
        let nextPosition = (currentPosition + offset + visible.count) % visible.count
        select(index: visible[nextPosition])
    }

    public func selectRandom() {
        let visible = visibleCityIndices
        guard !visible.isEmpty else { return }
        var nextPosition = randomIndexProvider(visible.count) % visible.count
        if visible.count > 1,
           visible[nextPosition] == selectedIndex
        {
            nextPosition = (nextPosition + 1) % visible.count
        }
        select(index: visible[nextPosition])
    }

    private func persistSelection() {
        guard let selectedCity else { return }
        userDefaults.set(selectedCity.file, forKey: defaultsKey)
    }

    private func persistContinent() {
        if let selectedContinent {
            userDefaults.set(selectedContinent, forKey: continentDefaultsKey)
        } else {
            userDefaults.removeObject(forKey: continentDefaultsKey)
        }
    }
}
