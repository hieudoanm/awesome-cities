import AppKit

/// Search field plus cascading continent/region/country popup controls used
/// at the top of the city picker window.
@MainActor
final class CityPickerFilterBarView: NSView {
    let searchField = NSSearchField(frame: .zero)
    let continentPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    let regionPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    let countryPopup = NSPopUpButton(frame: .zero, pullsDown: false)

    var onSearchChanged: (() -> Void)?
    var onContinentChanged: (() -> Void)?
    var onRegionChanged: (() -> Void)?
    var onCountryChanged: (() -> Void)?

    private var regionTitles: [String] = []
    private var countryTitles: [String] = []

    init(continents: [String]) {
        super.init(frame: .zero)
        configureSearchField()
        configure(
            popup: continentPopup,
            allTitle: "All Continents",
            width: 145,
            action: #selector(continentChanged)
        )
        configure(
            popup: regionPopup,
            allTitle: "All Regions",
            width: 165,
            action: #selector(regionChanged)
        )
        configure(
            popup: countryPopup,
            allTitle: "All Countries",
            width: 190,
            action: #selector(countryChanged)
        )
        continentPopup.addItems(withTitles: continents)

        let controls = NSStackView(views: [
            searchField,
            continentPopup,
            regionPopup,
            countryPopup,
        ])
        controls.orientation = .horizontal
        controls.spacing = 8
        controls.translatesAutoresizingMaskIntoConstraints = false
        addSubview(controls)
        NSLayoutConstraint.activate([
            controls.leadingAnchor.constraint(equalTo: leadingAnchor),
            controls.trailingAnchor.constraint(equalTo: trailingAnchor),
            controls.topAnchor.constraint(equalTo: topAnchor),
            controls.bottomAnchor.constraint(equalTo: bottomAnchor),
        ])
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    func syncContinent(_ continent: String?, continents: [String]) {
        if let continent, let index = continents.firstIndex(of: continent) {
            continentPopup.selectItem(at: index + 1)
        } else {
            continentPopup.selectItem(at: 0)
        }
    }

    func setRegions(_ titles: [String], selected: String?) {
        if titles != regionTitles {
            regionTitles = titles
            replaceItems(in: regionPopup, allTitle: "All Regions", titles: titles)
        }
        select(titles: titles, selected: selected, in: regionPopup)
    }

    func setCountries(_ titles: [String], selected: String?) {
        if titles != countryTitles {
            countryTitles = titles
            replaceItems(in: countryPopup, allTitle: "All Countries", titles: titles)
        }
        select(titles: titles, selected: selected, in: countryPopup)
    }

    private func configureSearchField() {
        searchField.placeholderString = "Search city, country, region, continent, or ISO code"
        searchField.target = self
        searchField.action = #selector(searchChanged)
        searchField.sendsWholeSearchString = false
        searchField.sendsSearchStringImmediately = true
    }

    private func configure(
        popup: NSPopUpButton,
        allTitle: String,
        width: CGFloat,
        action: Selector
    ) {
        popup.addItem(withTitle: allTitle)
        popup.target = self
        popup.action = action
        popup.font = .systemFont(ofSize: 12)
        popup.widthAnchor.constraint(equalToConstant: width).isActive = true
    }

    private func replaceItems(in popup: NSPopUpButton, allTitle: String, titles: [String]) {
        popup.removeAllItems()
        popup.addItem(withTitle: allTitle)
        popup.addItems(withTitles: titles)
    }

    private func select(titles: [String], selected: String?, in popup: NSPopUpButton) {
        if let selected, let index = titles.firstIndex(of: selected) {
            popup.selectItem(at: index + 1)
        } else {
            popup.selectItem(at: 0)
        }
    }

    @objc private func searchChanged() {
        onSearchChanged?()
    }

    @objc private func continentChanged() {
        onContinentChanged?()
    }

    @objc private func regionChanged() {
        onRegionChanged?()
    }

    @objc private func countryChanged() {
        onCountryChanged?()
    }
}
