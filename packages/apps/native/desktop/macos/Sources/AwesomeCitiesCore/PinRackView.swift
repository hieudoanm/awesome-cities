import AppKit

/// Three-slot pinning rack for the main window: the window-side management
/// surface for the Dock world clock. Filled slots show a small skyline with
/// the city name; clicking the skyline selects the city, the corner button
/// unpins it. Empty slots show a "+" that opens the picker in pin mode.
@MainActor
public final class PinRackView: NSView {
    public struct Entry {
        public let city: City
        public let image: NSImage?

        public init(city: City, image: NSImage?) {
            self.city = city
            self.image = image
        }
    }

    public var onAddCity: (() -> Void)?
    public var onSelectCity: ((City) -> Void)?
    public var onUnpinCity: ((City) -> Void)?

    private let slots = (0 ..< PinnedCities.maxCount).map { _ in RackSlotView() }

    public init() {
        super.init(frame: .zero)
        let row = NSStackView(views: slots)
        row.orientation = .horizontal
        row.spacing = 14
        row.translatesAutoresizingMaskIntoConstraints = false
        addSubview(row)
        NSLayoutConstraint.activate([
            row.leadingAnchor.constraint(equalTo: leadingAnchor),
            row.trailingAnchor.constraint(equalTo: trailingAnchor),
            row.topAnchor.constraint(equalTo: topAnchor),
            row.bottomAnchor.constraint(equalTo: bottomAnchor),
        ])
        for slot in slots {
            slot.onAdd = { [weak self] in self?.onAddCity?() }
            slot.onSelect = { [weak self] city in self?.onSelectCity?(city) }
            slot.onUnpin = { [weak self] city in self?.onUnpinCity?(city) }
        }
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func render(entries: [Entry]) {
        for (index, slot) in slots.enumerated() {
            if entries.indices.contains(index) {
                slot.render(city: entries[index].city, image: entries[index].image)
            } else {
                slot.render(city: nil, image: nil)
            }
        }
    }

    /// Test seams — internal, exercised through @testable import.
    var testFilledCount: Int { slots.filter { $0.testHasCity }.count }
    func testSlotCityName(_ index: Int) -> String { slots[index].testCityName }
    func testClickAdd(_ index: Int) { slots[index].testClickAdd() }
    func testClickUnpin(_ index: Int) { slots[index].testClickUnpin() }
}

/// One slot of the pinning rack.
@MainActor
final class RackSlotView: NSView {
    private static let imageSize = NSSize(width: 150, height: 50)

    private let imageButton = NSButton()
    private let addButton = NSButton()
    private let unpinButton = NSButton()
    private let nameLabel = NSTextField(labelWithString: "")
    private var city: City?

    var onAdd: (() -> Void)?
    var onSelect: ((City) -> Void)?
    var onUnpin: ((City) -> Void)?

    override init(frame: NSRect) {
        super.init(frame: frame)
        configureImageButton()
        configureAddButton()
        configureUnpinButton()
        nameLabel.font = .systemFont(ofSize: 10, weight: .medium)
        nameLabel.textColor = .secondaryLabelColor
        nameLabel.alignment = .center
        nameLabel.lineBreakMode = .byTruncatingTail
        nameLabel.maximumNumberOfLines = 1
        nameLabel.translatesAutoresizingMaskIntoConstraints = false
        addSubview(nameLabel)
        NSLayoutConstraint.activate([
            nameLabel.leadingAnchor.constraint(equalTo: leadingAnchor),
            nameLabel.trailingAnchor.constraint(equalTo: trailingAnchor),
            nameLabel.topAnchor.constraint(equalTo: imageButton.bottomAnchor, constant: 3),
            nameLabel.bottomAnchor.constraint(equalTo: bottomAnchor),
        ])
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    func render(city: City?, image: NSImage?) {
        self.city = city
        if let city {
            imageButton.image = image.map {
                PixelArtRenderer.resizedCopy(of: $0, size: Self.imageSize)
            }
            nameLabel.stringValue = city.capital
        } else {
            imageButton.image = nil
            nameLabel.stringValue = ""
        }
        imageButton.isHidden = city == nil
        unpinButton.isHidden = city == nil
        addButton.isHidden = city != nil
    }

    private func configureImageButton() {
        imageButton.isBordered = false
        imageButton.imageScaling = .scaleAxesIndependently
        imageButton.target = self
        imageButton.action = #selector(selectClicked)
        imageButton.wantsLayer = true
        imageButton.layer?.cornerRadius = 6
        imageButton.layer?.borderWidth = 1
        imageButton.layer?.borderColor = NSColor.separatorColor.cgColor
        imageButton.translatesAutoresizingMaskIntoConstraints = false
        addSubview(imageButton)
        NSLayoutConstraint.activate([
            imageButton.leadingAnchor.constraint(equalTo: leadingAnchor),
            imageButton.trailingAnchor.constraint(equalTo: trailingAnchor),
            imageButton.topAnchor.constraint(equalTo: topAnchor),
            imageButton.widthAnchor.constraint(equalToConstant: Self.imageSize.width),
            imageButton.heightAnchor.constraint(equalToConstant: Self.imageSize.height),
        ])
    }

    private func configureAddButton() {
        addButton.title = "+"
        addButton.isBordered = false
        addButton.font = .systemFont(ofSize: 22, weight: .ultraLight)
        addButton.contentTintColor = .secondaryLabelColor
        addButton.wantsLayer = true
        addButton.layer?.cornerRadius = 6
        addButton.layer?.borderWidth = 1
        addButton.layer?.borderColor = NSColor.separatorColor.cgColor
        addButton.target = self
        addButton.action = #selector(addClicked)
        addButton.translatesAutoresizingMaskIntoConstraints = false
        addSubview(addButton)
        NSLayoutConstraint.activate([
            addButton.leadingAnchor.constraint(equalTo: leadingAnchor),
            addButton.trailingAnchor.constraint(equalTo: trailingAnchor),
            addButton.topAnchor.constraint(equalTo: topAnchor),
            addButton.heightAnchor.constraint(equalToConstant: Self.imageSize.height),
        ])
    }

    private func configureUnpinButton() {
        unpinButton.isBordered = false
        unpinButton.image = NSImage(
            systemSymbolName: "xmark.circle.fill",
            accessibilityDescription: "Unpin city"
        )
        unpinButton.imageScaling = .scaleProportionallyDown
        unpinButton.contentTintColor = .secondaryLabelColor
        unpinButton.target = self
        unpinButton.action = #selector(unpinClicked)
        unpinButton.translatesAutoresizingMaskIntoConstraints = false
        addSubview(unpinButton)
        NSLayoutConstraint.activate([
            unpinButton.trailingAnchor.constraint(equalTo: imageButton.trailingAnchor, constant: -2),
            unpinButton.topAnchor.constraint(equalTo: imageButton.topAnchor, constant: 2),
            unpinButton.widthAnchor.constraint(equalToConstant: 16),
            unpinButton.heightAnchor.constraint(equalToConstant: 16),
        ])
    }

    @objc private func selectClicked() {
        if let city { onSelect?(city) }
    }

    @objc private func addClicked() {
        onAdd?()
    }

    @objc private func unpinClicked() {
        if let city { onUnpin?(city) }
    }

    var testHasCity: Bool { city != nil }
    var testCityName: String { nameLabel.stringValue }
    func testClickAdd() { addClicked() }
    func testClickUnpin() { unpinClicked() }
}
