import AppKit

@MainActor
public final class TouchBarCityStrip: NSScrubber, NSScrubberDataSource, NSScrubberDelegate {
    private static let itemIdentifier = NSUserInterfaceItemIdentifier("capital-city")

    public var onSelectCity: ((Int) -> Void)?

    private let cityStore: CityStore
    private let selection: CitySelectionController
    private var renderedVisibleIndices: [Int] = []

    public init(cityStore: CityStore, selection: CitySelectionController) {
        self.cityStore = cityStore
        self.selection = selection
        super.init(frame: NSRect(x: 0, y: 0, width: 800, height: 30))

        let layout = NSScrubberFlowLayout()
        layout.itemSize = NSSize(width: 92, height: 30)
        layout.itemSpacing = 4
        scrubberLayout = layout
        register(NSScrubberImageItemView.self, forItemIdentifier: Self.itemIdentifier)

        mode = .free
        isContinuous = false
        itemAlignment = .center
        floatsSelectionViews = true
        showsArrowButtons = true
        showsAdditionalContentIndicators = true
        selectionBackgroundStyle = .roundedBackground
        selectionOverlayStyle = .outlineOverlay
        backgroundColor = NSColor(calibratedWhite: 0.08, alpha: 1)
        dataSource = self
        delegate = self
    }

    @available(*, unavailable)
    public required init(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func render() {
        let indices = selection.visibleCityIndices
        if indices != renderedVisibleIndices {
            renderedVisibleIndices = indices
            reloadData()
        }
        guard let visiblePosition = selection.selectedVisiblePosition else {
            selectedIndex = -1
            return
        }
        selectedIndex = visiblePosition
        scrollItem(at: visiblePosition, to: .center)
    }

    public func numberOfItems(for _: NSScrubber) -> Int {
        selection.visibleCityIndices.count
    }

    public func scrubber(_ scrubber: NSScrubber, viewForItemAt index: Int) -> NSScrubberItemView {
        let visible = selection.visibleCityIndices
        guard visible.indices.contains(index) else { return NSScrubberItemView() }
        let city = selection.cities[visible[index]]
        guard let item = scrubber.makeItem(
            withIdentifier: Self.itemIdentifier,
            owner: nil
        ) as? NSScrubberImageItemView else {
            return NSScrubberItemView()
        }
        if let image = cityStore.image(for: city) {
            item.image = PixelArtRenderer.resizedCopy(
                of: image,
                size: NSSize(width: 90, height: 30)
            )
        }
        item.setAccessibilityLabel("Select \(city.accessibilitySummary)")
        return item
    }

    public func scrubber(_: NSScrubber, didSelectItemAt selectedIndex: Int) {
        let visible = selection.visibleCityIndices
        guard visible.indices.contains(selectedIndex) else { return }
        onSelectCity?(visible[selectedIndex])
    }

    /// Test seam — internal, exercised through @testable import.
    var testVisibleCount: Int { selection.visibleCityIndices.count }
}
