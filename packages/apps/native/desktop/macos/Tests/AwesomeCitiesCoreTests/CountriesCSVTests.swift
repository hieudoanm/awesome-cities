@testable import AwesomeCitiesCore
import XCTest

final class CountriesCSVTests: XCTestCase {
    func testDecodeReadsQuotedCommasAndContinents() throws {
        let csv = """
        id,name,code,capital,continent
        united-states,United States,US,"Washington, D.C.",North America
        france,France,FR,Paris,Europe
        """
        let countries = try CountriesCSV.decode(Data(csv.utf8))
        XCTAssertEqual(countries.count, 2)
        XCTAssertEqual(countries[0].capital, "Washington, D.C.")
        XCTAssertEqual(countries[0].continent, "North America")
        XCTAssertEqual(countries[1].code, "FR")
    }


    func testDecodeReadsCRLFRowsAndIgnoresAdditionalColumns() throws {
        let csv = "id,name,code,capital,continent,region\r\nfrance,France,FR,Paris,Europe,Western Europe\r\n"
        let countries = try CountriesCSV.decode(Data(csv.utf8))
        XCTAssertEqual(countries.count, 1)
        XCTAssertEqual(countries[0].name, "France")
        XCTAssertEqual(countries[0].continent, "Europe")
    }

    func testDecodeRejectsMissingRequiredColumn() {
        XCTAssertThrowsError(try CountriesCSV.decode(Data("id,name\nfrance,France\n".utf8))) { error in
            XCTAssertTrue(error.localizedDescription.contains("code"))
        }
    }
}
