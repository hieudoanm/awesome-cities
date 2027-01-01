import AppKit

@MainActor
public final class TouchBarWindow: NSWindow {
    public var touchBarProvider: TouchBarController?

    override public func makeTouchBar() -> NSTouchBar? {
        touchBarProvider?.makeTouchBar()
    }
}
