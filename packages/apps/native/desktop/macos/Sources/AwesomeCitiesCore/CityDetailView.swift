import AppKit

@MainActor
public final class CityDetailView: NSStackView {
    public var onPrevious: (() -> Void)?
    public var onNext: (() -> Void)?
    public var onRandom: (() -> Void)?

    private let imageView = NSImageView()
    private let capitalLabel = NSTextField(labelWithString: "")
    private let countryLabel = NSTextField(labelWithString: "")
    private let metadataLabel = NSTextField(labelWithString: "")
    private let previousButton = NSButton(title: "← Previous", target: nil, action: nil)
    private let randomButton = NSButton(title: "Random", target: nil, action: nil)
    private let nextButton = NSButton(title: "Next →", target: nil, action: nil)

    public init() {
        super.init(frame: .zero)
        orientation = .vertical
        alignment = .centerX
        spacing = 10

        imageView.imageScaling = .scaleNone
        imageView.widthAnchor.constraint(equalToConstant: 540).isActive = true
        imageView.heightAnchor.constraint(equalToConstant: 180).isActive = true
        imageView.wantsLayer = true
        imageView.layer?.cornerRadius = 8
        imageView.layer?.borderWidth = 1
        imageView.layer?.borderColor = NSColor.separatorColor.cgColor

        capitalLabel.font = .systemFont(ofSize: 24, weight: .bold)
        capitalLabel.alignment = .center
        countryLabel.font = .systemFont(ofSize: 14, weight: .medium)
        countryLabel.textColor = .secondaryLabelColor
        countryLabel.alignment = .center
        metadataLabel.font = .monospacedDigitSystemFont(ofSize: 11, weight: .regular)
        metadataLabel.textColor = .tertiaryLabelColor
        metadataLabel.alignment = .center

        previousButton.target = self
        previousButton.action = #selector(selectPrevious)
        randomButton.target = self
        randomButton.action = #selector(selectRandom)
        nextButton.target = self
        nextButton.action = #selector(selectNext)
        let controls = NSStackView(views: [previousButton, randomButton, nextButton])
        controls.orientation = .horizontal
        controls.spacing = 10

        addArrangedSubview(imageView)
        addArrangedSubview(capitalLabel)
        addArrangedSubview(countryLabel)
        addArrangedSubview(metadataLabel)
        addArrangedSubview(controls)
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func render(city: City?, image: NSImage?, positionText: String) {
        guard let city else {
            imageView.image = NSImage(
                systemSymbolName: "photo",
                accessibilityDescription: "No capital artwork"
            )
            capitalLabel.stringValue = "No capitals loaded"
            countryLabel.stringValue = ""
            metadataLabel.stringValue = positionText
            return
        }

        if let image {
            imageView.image = PixelArtRenderer.resizedCopy(
                of: image,
                size: NSSize(width: 540, height: 180)
            )
        } else {
            imageView.image = NSImage(
                systemSymbolName: "photo.badge.exclamationmark",
                accessibilityDescription: "Missing capital artwork"
            )
        }
        capitalLabel.stringValue = city.capital
        countryLabel.stringValue = city.country
        let code = city.code.isEmpty ? "" : " · \(city.code)"
        metadataLabel.stringValue = "\(positionText) · \(city.continent)\(code) · \(city.environment) · \(city.file)"
        imageView.setAccessibilityLabel(city.accessibilitySummary)
    }

    @objc private func selectPrevious() {
        onPrevious?()
    }

    @objc private func selectNext() {
        onNext?()
    }

    @objc private func selectRandom() {
        onRandom?()
    }
}
