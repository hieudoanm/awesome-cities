import AppKit

@MainActor
public enum GlassEffect {
    public static func windowBackground(containing view: NSView) -> NSVisualEffectView {
        let effect = NSVisualEffectView()
        effect.material = .underWindowBackground
        effect.blendingMode = .behindWindow
        effect.state = .active
        effect.addSubview(view)
        view.translatesAutoresizingMaskIntoConstraints = false
        NSLayoutConstraint.activate([
            view.leadingAnchor.constraint(equalTo: effect.leadingAnchor),
            view.trailingAnchor.constraint(equalTo: effect.trailingAnchor),
            view.topAnchor.constraint(equalTo: effect.topAnchor),
            view.bottomAnchor.constraint(equalTo: effect.bottomAnchor),
        ])
        return effect
    }
}
