import AppKit

/// Single-city content for the persistent transparent bottom bar: the selected
/// skyline at 1.5× size (270×90), bottom-aligned so it touches the Dock, with
/// the city name and temperature in a row directly above the artwork.
@MainActor
public final class CurrentCityBarView: NSView {
    static let imageSize = NSSize(width: 270, height: 90)

    private let imageView = NSImageView()
    private let cityLabel = NSTextField(labelWithString: "")

    public init() {
        super.init(frame: NSRect(x: 0, y: 0, width: 1200, height: BottomBarWindow.barHeight))
        configureImageView()
        configureLabel()
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func render(
        city: City?,
        image: NSImage?,
        weather: WeatherCondition? = nil
    ) {
        guard let city else {
            imageView.image = nil
            cityLabel.stringValue = ""
            return
        }
        imageView.image = image.map {
            PixelArtRenderer.resizedCopy(of: $0, size: Self.imageSize)
        }
        var text = city.capital
        if let weather {
            text += " · \(weather.temperatureText)"
        }
        cityLabel.stringValue = text
    }

    private func configureImageView() {
        imageView.imageScaling = .scaleAxesIndependently
        imageView.translatesAutoresizingMaskIntoConstraints = false
        addSubview(imageView)
        NSLayoutConstraint.activate([
            imageView.centerXAnchor.constraint(equalTo: centerXAnchor),
            imageView.bottomAnchor.constraint(equalTo: bottomAnchor),
            imageView.widthAnchor.constraint(equalToConstant: Self.imageSize.width),
            imageView.heightAnchor.constraint(equalToConstant: Self.imageSize.height),
        ])
    }

    private func configureLabel() {
        cityLabel.font = .systemFont(ofSize: 12, weight: .semibold)
        cityLabel.textColor = .white
        cityLabel.lineBreakMode = .byTruncatingTail
        cityLabel.maximumNumberOfLines = 1
        cityLabel.alignment = .center
        cityLabel.shadow = {
            let shadow = NSShadow()
            shadow.shadowColor = NSColor.black.withAlphaComponent(0.85)
            shadow.shadowBlurRadius = 3
            shadow.shadowOffset = NSSize(width: 0, height: -1)
            return shadow
        }()
        cityLabel.translatesAutoresizingMaskIntoConstraints = false
        addSubview(cityLabel)
        NSLayoutConstraint.activate([
            cityLabel.centerXAnchor.constraint(equalTo: centerXAnchor),
            cityLabel.bottomAnchor.constraint(equalTo: imageView.topAnchor, constant: -3),
        ])
    }

    /// Test seams — internal, exercised through @testable import.
    var testCityText: String { cityLabel.stringValue }
    var testImagePresent: Bool { imageView.image != nil }
}
