import AppKit

/// Reusable artwork-plus-title row used by the searchable city picker table.
@MainActor
final class CityPickerTableCellView: NSTableCellView {
    private var pinButton: NSButton?
    private var onTogglePin: (() -> Void)?

    static func make(identifier: NSUserInterfaceItemIdentifier) -> CityPickerTableCellView {
        let cell = CityPickerTableCellView()
        let imageView = NSImageView()
        let textField = NSTextField(labelWithString: "")
        let pin = NSButton()
        imageView.translatesAutoresizingMaskIntoConstraints = false
        textField.translatesAutoresizingMaskIntoConstraints = false
        pin.translatesAutoresizingMaskIntoConstraints = false
        imageView.imageScaling = .scaleAxesIndependently
        textField.lineBreakMode = .byTruncatingTail
        pin.isBordered = false
        pin.imagePosition = .imageOnly
        pin.imageScaling = .scaleProportionallyDown
        pin.target = cell
        pin.action = #selector(togglePin)
        pin.contentTintColor = .secondaryLabelColor
        cell.addSubview(imageView)
        cell.addSubview(textField)
        cell.addSubview(pin)
        cell.imageView = imageView
        cell.textField = textField
        cell.pinButton = pin
        NSLayoutConstraint.activate([
            imageView.leadingAnchor.constraint(equalTo: cell.leadingAnchor, constant: 8),
            imageView.centerYAnchor.constraint(equalTo: cell.centerYAnchor),
            imageView.widthAnchor.constraint(equalToConstant: 84),
            imageView.heightAnchor.constraint(equalToConstant: 28),
            textField.leadingAnchor.constraint(equalTo: imageView.trailingAnchor, constant: 10),
            textField.trailingAnchor.constraint(equalTo: pin.leadingAnchor, constant: -8),
            textField.centerYAnchor.constraint(equalTo: cell.centerYAnchor),
            pin.trailingAnchor.constraint(equalTo: cell.trailingAnchor, constant: -8),
            pin.centerYAnchor.constraint(equalTo: cell.centerYAnchor),
            pin.widthAnchor.constraint(equalToConstant: 22),
            pin.heightAnchor.constraint(equalToConstant: 22),
        ])
        cell.identifier = identifier
        return cell
    }

    @objc private func togglePin() {
        onTogglePin?()
    }

    func render(
        city: City,
        image: NSImage?,
        isPinned: Bool = false,
        canPin: Bool = true,
        onTogglePin: (() -> Void)? = nil
    ) {
        textField?.stringValue = "\(city.displayName) · \(city.continent)"
        imageView?.image = image.map {
            PixelArtRenderer.resizedCopy(of: $0, size: NSSize(width: 84, height: 28))
        }
        self.onTogglePin = onTogglePin
        let symbol = isPinned ? "pin.fill" : "pin"
        pinButton?.image = NSImage(
            systemSymbolName: symbol,
            accessibilityDescription: isPinned ? "Unpin city" : "Pin city"
        )
        pinButton?.contentTintColor = isPinned ? .controlAccentColor : .secondaryLabelColor
        // full rack: an unpinnable row dims the affordance rather than hiding it
        pinButton?.isEnabled = isPinned || canPin
        pinButton?.alphaValue = pinButton?.isEnabled == true ? 1 : 0.35
    }
}
