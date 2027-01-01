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
    private let stripView = TouchBarStripView(
        frame: NSRect(
            x: 0, y: 0,
            width: TouchBarStripView.slotSize.width * CGFloat(PinnedCities.maxCount),
            height: TouchBarStripView.slotSize.height
        )
    )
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
        touchBar.defaultItemIdentifiers = [.weather, .selectedCity, .controlStrip]
        cachedTouchBar = touchBar
        render()
        return touchBar
    }

    /// Refresh the weather item. A nil condition collapses it.
    public func renderWeather(_ condition: WeatherCondition?) {
        stripLabel.stringValue = condition?.temperatureText ?? ""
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
        if identifier == .controlStrip {
            stripImage.imageScaling = .scaleAxesIndependently
            stripImage.translatesAutoresizingMaskIntoConstraints = false
            stripImage.widthAnchor.constraint(equalToConstant: 44).isActive = true
            stripImage.heightAnchor.constraint(equalToConstant: 22).isActive = true
            stripLabel.font = .monospacedDigitSystemFont(ofSize: 11, weight: .medium)
            stripLabel.textColor = .white
            let stack = NSStackView(views: [stripImage, stripLabel])
            stack.orientation = .horizontal
            stack.spacing = 4
            stack.alignment = .centerY
            let item = NSCustomTouchBarItem(identifier: identifier)
            item.view = stack
            renderControlStrip()
            return item
        }
        if identifier == .selectedCity {
            let item = NSCustomTouchBarItem(identifier: identifier)
            item.view = stripView
            return item
        }
        return nil
    }

    // MARK: - Control Strip presence

    private let stripImage = NSImageView()
    private let stripLabel = NSTextField(labelWithString: "")
    private var stripPinned = false

    /// The Control Strip is the always-visible trailing segment of the Touch
    /// Bar: presenting a system-modal touch bar there keeps AwesomeCities on
    /// the Touch Bar even when another app is frontmost. The system tray area
    /// is narrow, so the pinned item is a compact skyline thumbnail with the
    /// temperature — no city name.
    private func makeControlStripTouchBar() -> NSTouchBar {
        // the system-modal presentation expands into the *entire* touch bar
        // when the control-strip item is tapped, so what gets presented is
        // the full weather-and-three-cities strip, not a tray-only bar
        makeTouchBar()
    }

    /// The system-modal Touch Bar API — presentSystemModalTouchBar — was
    /// public in macOS 10.14 but has since been dropped from the SDK headers;
    /// the class methods still exist in AppKit at runtime, so they are
    /// invoked dynamically with a capability check. On hardware or system
    /// versions without the machinery this degrades to a no-op.
    private enum SystemModal {
        private static let presentSelector = NSSelectorFromString(
            "presentSystemModalTouchBar:systemTrayItemIdentifier:"
        )
        private static let dismissSelector = NSSelectorFromString(
            "dismissSystemModalTouchBar:"
        )

        static var isAvailable: Bool {
            NSTouchBar.responds(to: presentSelector)
        }

        static func present(_ touchBar: NSTouchBar, identifier: NSTouchBarItem.Identifier) {
            guard isAvailable else { return }
            _ = (NSTouchBar.self as AnyObject).perform(
                presentSelector,
                with: touchBar,
                with: identifier.rawValue as NSString
            )
        }

        static func dismiss(_ touchBar: NSTouchBar) {
            guard NSTouchBar.responds(to: dismissSelector) else { return }
            _ = (NSTouchBar.self as AnyObject).perform(dismissSelector, with: touchBar)
        }
    }

    /// Pin the compact item into the Control Strip. On Macs without a Touch
    /// Bar this is a silent no-op. Repeated presentation of an already
    /// presented touch bar is harmless.
    public func pinToControlStrip() {
        guard SystemModal.isAvailable else { return }
        let touchBar = makeControlStripTouchBar()
        SystemModal.present(touchBar, identifier: .controlStrip)
        stripPinned = true
    }

    public func unpinFromControlStrip() {
        SystemModal.dismiss(makeControlStripTouchBar())
        stripPinned = false
    }

    public var isPinnedToControlStrip: Bool { stripPinned }

    /// Keep the pinned thumbnail current as the selection and weather change.
    private var stripCity: City?

    private func renderControlStrip() {
        stripImage.image = nil
        guard stripPinned else { return }
        if let city = stripCity ?? selection.selectedCity, let image = cityStore.image(for: city) {
            stripImage.image = PixelArtRenderer.resizedCopy(
                of: image,
                size: NSSize(width: 44, height: 22)
            )
        }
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

    /// Re-render the city strip: up to three cities, already ordered by the
    /// caller (pinned west-to-east, or the single selected city fallback).
    /// The touch bar strip mirrors the bottom bar — contiguous skylines,
    /// name badges, vehicles travelling across city boundaries.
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
        stripView.render(
            entries: resolved.prefix(PinnedCities.maxCount).map { city in
                TouchBarStripView.Entry(city: city, image: cityStore.image(for: city))
            }
        )
        stripCity = resolved.first
        renderControlStrip()
    }

    /// Test seams — internal, exercised through @testable import.
    var testWeatherText: String { weatherLabel.stringValue }
    var testStripText: String { stripLabel.stringValue }
    var testStripViewBadges: Int { stripView.testBadgeCount }
    func testStripBadge(_ index: Int) -> String { stripView.testBadge(index) }
    var testStripLaneLength: Double { stripView.testTraffic.testLength }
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
