import AppKit

/// Reusable artwork-plus-title row used by the searchable city picker table.
@MainActor
final class CityPickerTableCellView: NSTableCellView {
    static func make(identifier: NSUserInterfaceItemIdentifier) -> CityPickerTableCellView {
        let cell = CityPickerTableCellView()
        let imageView = NSImageView()
        let textField = NSTextField(labelWithString: "")
        imageView.translatesAutoresizingMaskIntoConstraints = false
        textField.translatesAutoresizingMaskIntoConstraints = false
        imageView.imageScaling = .scaleAxesIndependently
        textField.lineBreakMode = .byTruncatingTail
        cell.addSubview(imageView)
        cell.addSubview(textField)
        cell.imageView = imageView
        cell.textField = textField
        NSLayoutConstraint.activate([
            imageView.leadingAnchor.constraint(equalTo: cell.leadingAnchor, constant: 8),
            imageView.centerYAnchor.constraint(equalTo: cell.centerYAnchor),
            imageView.widthAnchor.constraint(equalToConstant: 84),
            imageView.heightAnchor.constraint(equalToConstant: 28),
            textField.leadingAnchor.constraint(equalTo: imageView.trailingAnchor, constant: 10),
            textField.trailingAnchor.constraint(equalTo: cell.trailingAnchor, constant: -8),
            textField.centerYAnchor.constraint(equalTo: cell.centerYAnchor),
        ])
        cell.identifier = identifier
        return cell
    }

    func render(city: City, image: NSImage?) {
        textField?.stringValue = "\(city.displayName) · \(city.continent)"
        imageView?.image = image.map {
            PixelArtRenderer.resizedCopy(of: $0, size: NSSize(width: 84, height: 28))
        }
    }
}
