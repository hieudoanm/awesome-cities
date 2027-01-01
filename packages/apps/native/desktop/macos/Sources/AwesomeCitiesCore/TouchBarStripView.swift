import AppKit

/// The Touch Bar city strip: the bottom bar in miniature. Up to three city
/// skylines sit contiguously so the shared traffic lane can drive vehicles
/// from one skyline straight into the next, each slot carrying a small name
/// badge at its top edge. Only pinned slots are visible — one or two cities
/// render a one- or two-slot strip centered in the touch bar, with no empty
/// placeholder padding. A 15fps timer steps the traffic exactly like the
/// Dock bar — the touch bar view hierarchy redraws through the ordinary
/// AppKit invalidation path.
@MainActor
public final class TouchBarStripView: NSView {
    public static let slotSize = NSSize(width: 100, height: 30)

    public struct Entry {
        public let city: City
        public let image: NSImage?

        public init(city: City, image: NSImage?) {
            self.city = city
            self.image = image
        }
    }

    private let row = NSStackView()
    private var slotContainers: [NSView] = []
    private var slotImageViews: [NSImageView] = []
    private var slotBadges: [NSTextField] = []
    private let traffic = TrafficLaneView()
    private var trafficTimer: Timer?

    override public init(frame frameRect: NSRect) {
        super.init(frame: frameRect)
        row.orientation = .horizontal
        row.spacing = 0
        row.alignment = .centerY
        row.translatesAutoresizingMaskIntoConstraints = false
        for _ in 0 ..< PinnedCities.maxCount {
            row.addArrangedSubview(makeSlot())
        }
        addSubview(row)
        traffic.translatesAutoresizingMaskIntoConstraints = false
        addSubview(traffic)
        NSLayoutConstraint.activate([
            // centered rather than edge-pinned: the row hugs the visible
            // slots, and hiding trailing slots shrinks the strip symmetrically
            row.centerXAnchor.constraint(equalTo: centerXAnchor),
            row.topAnchor.constraint(equalTo: topAnchor),
            row.bottomAnchor.constraint(equalTo: bottomAnchor),
            traffic.leadingAnchor.constraint(equalTo: row.leadingAnchor),
            traffic.trailingAnchor.constraint(equalTo: row.trailingAnchor),
            traffic.topAnchor.constraint(equalTo: row.topAnchor),
            traffic.bottomAnchor.constraint(equalTo: row.bottomAnchor),
        ])
        trafficTimer = Timer.scheduledTimer(withTimeInterval: 1.0 / 15.0, repeats: true) { [weak self] _ in
            Task { @MainActor in self?.traffic.step() }
        }
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    private func makeSlot() -> NSView {
        let container = NSView()
        container.translatesAutoresizingMaskIntoConstraints = false
        container.widthAnchor.constraint(equalToConstant: Self.slotSize.width).isActive = true
        container.heightAnchor.constraint(equalToConstant: Self.slotSize.height).isActive = true
        let imageView = NSImageView()
        imageView.imageScaling = .scaleAxesIndependently
        imageView.translatesAutoresizingMaskIntoConstraints = false
        container.addSubview(imageView)
        let badge = NSTextField(labelWithString: "")
        badge.font = .systemFont(ofSize: 8, weight: .semibold)
        badge.textColor = .white
        badge.lineBreakMode = .byTruncatingTail
        badge.maximumNumberOfLines = 1
        badge.translatesAutoresizingMaskIntoConstraints = false
        container.addSubview(badge)
        NSLayoutConstraint.activate([
            imageView.leadingAnchor.constraint(equalTo: container.leadingAnchor),
            imageView.trailingAnchor.constraint(equalTo: container.trailingAnchor),
            imageView.topAnchor.constraint(equalTo: container.topAnchor),
            imageView.bottomAnchor.constraint(equalTo: container.bottomAnchor),
            badge.leadingAnchor.constraint(equalTo: container.leadingAnchor, constant: 3),
            badge.topAnchor.constraint(equalTo: container.topAnchor, constant: 1),
            badge.widthAnchor.constraint(lessThanOrEqualToConstant: Self.slotSize.width - 6),
        ])
        slotImageViews.append(imageView)
        slotBadges.append(badge)
        slotContainers.append(container)
        return container
    }

    /// Re-render the slots and reconfigure the shared lane with the union of
    /// the displayed cities' vehicles — matching the Dock bar's behaviour so
    /// the touch bar reads as the same world, miniaturised.
    public func render(entries: [Entry]) {
        for index in slotImageViews.indices {
            guard entries.indices.contains(index) else {
                slotImageViews[index].image = nil
                slotBadges[index].stringValue = ""
                slotContainers[index].isHidden = true
                continue
            }
            let entry = entries[index]
            if let image = entry.image {
                slotImageViews[index].image = PixelArtRenderer.resizedCopy(
                    of: image,
                    size: Self.slotSize
                )
            } else {
                slotImageViews[index].image = nil
            }
            slotBadges[index].stringValue = entry.city.capital
            slotContainers[index].isHidden = false
        }
        // the strip itself shrinks to the pinned count so the touch bar does
        // not reserve blank space for unfilled slots
        let visibleCount = max(entries.count, 1)
        frame.size.width = Self.slotSize.width * CGFloat(visibleCount)
        var vehicles: [String] = []
        for entry in entries {
            for name in entry.city.vehicles where !vehicles.contains(name) {
                vehicles.append(name)
            }
        }
        traffic.configure(
            vehicles: vehicles,
            water: false,
            length: TrafficLaneView.segmentWidth * Double(max(entries.count, 1))
        )
    }

    /// Test seams — internal, exercised through @testable import.
    var testBadgeCount: Int { slotBadges.filter { !$0.stringValue.isEmpty }.count }
    func testBadge(_ index: Int) -> String {
        guard slotBadges.indices.contains(index) else { return "" }
        return slotBadges[index].stringValue
    }

    var testTraffic: TrafficLaneView { traffic }
    var testVisibleSlotCount: Int { slotContainers.filter { !$0.isHidden }.count }
    var testPopulatedSlots: Int { slotImageViews.filter { $0.image != nil }.count }
}
