import AppKit
import WebKit

final class LabApplication: NSObject, NSApplicationDelegate, WKNavigationDelegate {
    private let name = "硬件实验室"
    private let page = Bundle.main.url(forResource: "Lab", withExtension: "html")
    private var window: NSWindow!
    private var webView: WKWebView!

    func applicationDidFinishLaunching(_ notification: Notification) {
        guard let page else {
            let alert = NSAlert()
            alert.messageText = "应用包缺少实验页面"
            alert.informativeText = "请使用完整的硬件实验室应用。"
            alert.runModal()
            NSApp.terminate(nil)
            return
        }
        makeMenus()
        let screen = NSScreen.main!.visibleFrame
        let size = NSSize(width: min(1340, screen.width - 40), height: min(842, screen.height - 65))
        let bounds = NSRect(origin: .zero, size: size)
        let config = WKWebViewConfiguration()
        config.websiteDataStore = .nonPersistent()
        webView = WKWebView(frame: bounds, configuration: config)
        webView.navigationDelegate = self
        webView.allowsLinkPreview = false
        window = NSWindow(contentRect: bounds, styleMask: [.titled, .closable, .miniaturizable, .resizable], backing: .buffered, defer: false)
        window.title = "硬件实验室 · MyCPU-8"
        window.contentMinSize = NSSize(width: 740, height: 500)
        window.isReleasedWhenClosed = false
        window.contentView = webView
        window.center()
        window.setFrameAutosaveName("HardwareLabWindow")
        window.makeKeyAndOrderFront(nil)
        window.makeFirstResponder(webView)
        webView.loadFileURL(page, allowingReadAccessTo: page)
        NSApp.activate(ignoringOtherApps: true)
    }

    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        let allowed = action.targetFrame?.isMainFrame == true && action.request.url?.standardizedFileURL == page?.standardizedFileURL
        decisionHandler(allowed ? .allow : .cancel)
    }

    func applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication) -> Bool { true }

    func applicationShouldHandleReopen(_ sender: NSApplication, hasVisibleWindows flag: Bool) -> Bool {
        if window.isMiniaturized { window.deminiaturize(nil) }
        window.makeKeyAndOrderFront(nil)
        return true
    }

    private func makeMenus() {
        let bar = NSMenu()
        func menu(_ title: String) -> NSMenu {
            let item = NSMenuItem()
            let submenu = NSMenu(title: title)
            bar.addItem(item)
            item.submenu = submenu
            return submenu
        }
        let app = menu(name)
        app.addItem(withTitle: "关于" + name, action: #selector(NSApplication.orderFrontStandardAboutPanel(_:)), keyEquivalent: "")
        app.addItem(.separator())
        app.addItem(withTitle: "隐藏" + name, action: #selector(NSApplication.hide(_:)), keyEquivalent: "h")
        app.addItem(withTitle: "隐藏其他应用", action: #selector(NSApplication.hideOtherApplications(_:)), keyEquivalent: "h").keyEquivalentModifierMask = [.command, .option]
        app.addItem(withTitle: "全部显示", action: #selector(NSApplication.unhideAllApplications(_:)), keyEquivalent: "")
        app.addItem(.separator())
        app.addItem(withTitle: "退出" + name, action: #selector(NSApplication.terminate(_:)), keyEquivalent: "q")

        let edit = menu("编辑")
        edit.addItem(withTitle: "撤销", action: Selector(("undo:")), keyEquivalent: "z")
        edit.addItem(withTitle: "重做", action: Selector(("redo:")), keyEquivalent: "Z")
        edit.addItem(.separator())
        edit.addItem(withTitle: "剪切", action: #selector(NSText.cut(_:)), keyEquivalent: "x")
        edit.addItem(withTitle: "拷贝", action: #selector(NSText.copy(_:)), keyEquivalent: "c")
        edit.addItem(withTitle: "粘贴", action: #selector(NSText.paste(_:)), keyEquivalent: "v")
        edit.addItem(withTitle: "全选", action: #selector(NSText.selectAll(_:)), keyEquivalent: "a")

        let labs = menu("实验")
        for (index, title) in ["逻辑门", "半加器", "全加器", "8 位 ALU", "教学 CPU"].enumerated() {
            let item = labs.addItem(withTitle: title, action: #selector(changeLab(_:)), keyEquivalent: String(index + 1))
            item.target = self
            item.tag = index
        }
        let windows = menu("窗口")
        windows.addItem(withTitle: "关闭", action: #selector(NSWindow.performClose(_:)), keyEquivalent: "w")
        windows.addItem(withTitle: "最小化", action: #selector(NSWindow.performMiniaturize(_:)), keyEquivalent: "m")
        windows.addItem(withTitle: "缩放", action: #selector(NSWindow.performZoom(_:)), keyEquivalent: "")
        windows.addItem(withTitle: "切换全屏", action: #selector(NSWindow.toggleFullScreen(_:)), keyEquivalent: "f").keyEquivalentModifierMask = [.control, .command]
        NSApp.windowsMenu = windows
        let help = menu("帮助")
        help.addItem(withTitle: "实验手册", action: #selector(showGuide), keyEquivalent: "/").target = self
        NSApp.mainMenu = bar
    }

    @objc private func changeLab(_ sender: NSMenuItem) {
        webView.evaluateJavaScript("if (!document.getElementById('dialog').open) go(\(sender.tag))")
    }

    @objc private func showGuide() {
        webView.evaluateJavaScript("if (!document.getElementById('dialog').open) help()")
    }
}

let app = NSApplication.shared
let delegate = LabApplication()
app.setActivationPolicy(.regular)
app.delegate = delegate
app.run()
