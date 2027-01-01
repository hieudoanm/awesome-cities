import AppKit

@MainActor
public final class TouchBarController: NSObject, NSTouchBarDelegate {
    public var onSelectCity: ((Int) -> Void)? {
        get { cityStrip.onSelectCity }
        set { cityStrip.onSelectCity = newValue }
    }

    private var cachedTouchBar: NSTouchBar?
    private let cityStrip: TouchBarCityStrip

    public init(cityStore: CityStore, selection: CitySelectionController) {
        cityStrip = TouchBarCityStrip(cityStore: cityStore, selection: selection)
        super.init()
    }

    public func makeTouchBar() -> NSTouchBar {
        if let cachedTouchBar { return cachedTouchBar }
        let touchBar = NSTouchBar()
        touchBar.delegate = self
        touchBar.defaultItemIdentifiers = [.cityStrip]
        cachedTouchBar = touchBar
        render()
        return touchBar
    }

    public func touchBar(
        _: NSTouchBar,
        makeItemForIdentifier identifier: NSTouchBarItem.Identifier
    ) -> NSTouchBarItem? {
        guard identifier == .cityStrip else { return nil }
        let item = NSCustomTouchBarItem(identifier: identifier)
        item.view = cityStrip
        return item
    }

    public func render() {
        cityStrip.render()
    }

    /// Test seam — internal, exercised through @testable import.
    var testCityStrip: TouchBarCityStrip { cityStrip }
}
