import AppKit

/// The Touch Bar shows only what concerns the user's cities: a leading weather
/// item and up to three pinned city skylines with their names, ordered
/// west-to-east by timezone. With nothing pinned it falls back to the single
/// selected city.
@MainActor
public final class TouchBarController: NSObject, NSTouchBarDelegate {
    private var cachedTouchBar: NSTouchBar?
    private let weatherIcon = NSImageView()
    private let weatherLabel = NSTextField(labelWithString: "")
    private let cityRow = NSStackView()
    private let cityStore: CityStore
    private let selection: CitySelectionController

    public init(cityStore: CityStore, selection: CitySelectionController) {
        self.cityStore = cityStore
        self.selection = selection
        super.init()
    }

    public func makeTouchBar() -> NSTouchBar {
        if let cachedTouchBar { return cachedTouchBar }
        let touchBar = NSTouchBar()
        touchBar.delegate = self
        touchBar.defaultItemIdentifiers = [.weather, .selectedCity]
        cachedTouchBar = touchBar
        render()
        return touchBar
    }

    /// Refresh the weather item. A nil condition collapses it.
    public func renderWeather(_ condition: WeatherCondition?) {
        guard let condition else {
            weatherIcon.image = nil
            weatherLabel.stringValue = ""
            return
        }
        weatherIcon.image = NSImage(
            systemSymbolName: condition.symbolName,
            accessibilityDescription: condition.summary
        )
        weatherLabel.stringValue = condition.temperatureText
    }

    public func touchBar(
        _: NSTouchBar,
        makeItemForIdentifier identifier: NSTouchBarItem.Identifier
    ) -> NSTouchBarItem? {
        if identifier == .weather {
            weatherIcon.imageScaling = .scaleProportionallyDown
            weatherIcon.symbolConfiguration = NSImage.SymbolConfiguration(pointSize: 15, weight: .regular)
            weatherLabel.font = .monospacedDigitSystemFont(ofSize: 13, weight: .medium)
            weatherLabel.textColor = .white
            let stack = NSStackView(views: [weatherIcon, weatherLabel])
            stack.orientation = .horizontal
            stack.spacing = 5
            stack.alignment = .centerY
            stack.edgeInsets = NSEdgeInsets(top: 0, left: 8, bottom: 0, right: 6)
            let item = NSCustomTouchBarItem(identifier: identifier)
            item.view = stack
            return item
        }
        if identifier == .selectedCity {
            cityRow.orientation = .horizontal
            cityRow.spacing = 12
            cityRow.alignment = .centerY
            cityRow.edgeInsets = NSEdgeInsets(top: 0, left: 8, bottom: 0, right: 10)
            let item = NSCustomTouchBarItem(identifier: identifier)
            item.view = cityRow
            return item
        }
        return nil
    }

    private static func citySubview(city: City, image: NSImage?) -> NSView {
        let imageView = NSImageView()
        imageView.imageScaling = .scaleAxesIndependently
        imageView.translatesAutoresizingMaskIntoConstraints = false
        imageView.widthAnchor.constraint(equalToConstant: 66).isActive = true
        imageView.heightAnchor.constraint(equalToConstant: 22).isActive = true
        if let image {
            imageView.image = PixelArtRenderer.resizedCopy(
                of: image,
                size: NSSize(width: 66, height: 22)
            )
        }
        let label = NSTextField(labelWithString: city.capital)
        label.font = .systemFont(ofSize: 11, weight: .medium)
        label.textColor = .white
        label.lineBreakMode = .byTruncatingTail
        label.maximumNumberOfLines = 1
        let stack = NSStackView(views: [imageView, label])
        stack.orientation = .horizontal
        stack.spacing = 6
        stack.alignment = .centerY
        return stack
    }

    /// Re-render the city row: up to three cities, already ordered by the
    /// caller (pinned west-to-east, or the single selected city fallback).
    public func render(cities: [City]? = nil) {
        let resolved = cities ?? selection.selectedCity.map { [$0] } ?? []
        for view in cityRow.arrangedSubviews {
            cityRow.removeArrangedSubview(view)
            view.removeFromSuperview()
        }
        for city in resolved.prefix(PinnedCities.maxCount) {
            cityRow.addArrangedSubview(
                Self.citySubview(city: city, image: cityStore.image(for: city))
            )
        }
    }

    /// Test seams — internal, exercised through @testable import.
    var testWeatherText: String { weatherLabel.stringValue }
    var testCityCount: Int { cityRow.arrangedSubviews.count }
    func testCityLabel(_ index: Int) -> String {
        guard cityRow.arrangedSubviews.indices.contains(index),
              let stack = cityRow.arrangedSubviews[index] as? NSStackView
        else { return "" }
        return stack.arrangedSubviews
            .compactMap { ($0 as? NSTextField)?.stringValue }
            .joined()
    }
}
