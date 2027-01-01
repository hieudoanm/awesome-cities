import AppKit

/// The persistent bottom bar: a borderless, non-activating panel pinned to the
/// bottom edge of the screen so the city skylines sit directly on top of the
/// Dock. It stays visible when the main window closes and survives space
/// switches; clicks land without activating the app.
@MainActor
public final class BottomBarWindow: NSPanel {
    public static let barHeight: CGFloat = 38

    public init(contentView: NSView) {
        super.init(
            contentRect: NSRect(x: 0, y: 0, width: 1200, height: Self.barHeight),
            styleMask: [.borderless, .nonactivatingPanel],
            backing: .buffered,
            defer: false
        )
        isOpaque = true
        backgroundColor = NSColor(calibratedWhite: 0.08, alpha: 1)
        level = .floating
        collectionBehavior = [.canJoinAllSpaces, .stationary, .ignoresCycle]
        isMovable = false
        hidesOnDeactivate = false
        isReleasedWhenClosed = false
        contentView.frame = NSRect(x: 0, y: 0, width: 1200, height: Self.barHeight)
        contentView.autoresizingMask = [.width, .height]
        self.contentView = contentView
        positionOverDock()
    }

    /// Pin the bar to the bottom of the main screen: full width, its bottom
    /// edge flush with the top of the Dock area (`visibleFrame` already
    /// excludes the Dock when it is not auto-hidden).
    public func positionOverDock(screen: NSScreen? = NSScreen.main) {
        guard let screen else { return }
        let frame = NSRect(
            x: screen.frame.minX,
            y: screen.visibleFrame.minY,
            width: screen.frame.width,
            height: Self.barHeight
        )
        setFrame(frame, display: true)
    }

    /// Borderless non-activating panels are not key/main candidates by default;
    /// the bar never wants focus, but it must still accept mouse input.
    override public var canBecomeKey: Bool { false }
    override public var canBecomeMain: Bool { false }
}
