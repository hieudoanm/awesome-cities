import Foundation

public struct CountryRecord: Equatable, Hashable, Sendable {
    public let id: String
    public let name: String
    public let code: String
    public let capital: String
    public let continent: String
    public let region: String

    public init(
        id: String,
        name: String,
        code: String,
        capital: String,
        continent: String,
        region: String = ""
    ) {
        self.id = id
        self.name = name
        self.code = code
        self.capital = capital
        self.continent = continent
        self.region = region
    }

    public var capitalKey: String {
        "\(name)\n\(capital)".lowercased()
    }
}

public enum CountriesCSV {
    public static func decode(_ data: Data) throws -> [CountryRecord] {
        guard let text = String(data: data, encoding: .utf8) else {
            throw CountriesCSVError.invalidUTF8
        }
        let rows = parseRows(text)
        guard let header = rows.first else { throw CountriesCSVError.emptyFile }
        let columns = Dictionary(uniqueKeysWithValues: header.enumerated().map { ($1, $0) })
        for required in ["id", "name", "code", "capital", "continent"] where columns[required] == nil {
            throw CountriesCSVError.missingColumn(required)
        }
        return try rows.dropFirst().filter { !$0.allSatisfy(\.isEmpty) }.map { row in
            func value(_ column: String) throws -> String {
                guard let index = columns[column], row.indices.contains(index) else {
                    throw CountriesCSVError.missingColumn(column)
                }
                return row[index]
            }
            let region = columns["region"].flatMap { row.indices.contains($0) ? row[$0] : nil } ?? ""
            return CountryRecord(
                id: try value("id"),
                name: try value("name"),
                code: try value("code"),
                capital: try value("capital"),
                continent: try value("continent"),
                region: region
            )
        }
    }

    /// Small RFC-4180-style parser covering quoted commas and double quotes,
    /// which are needed for capitals such as "Washington, D.C.".
    static func parseRows(_ text: String) -> [[String]] {
        let normalized = text
            .replacingOccurrences(of: "\r\n", with: "\n")
            .replacingOccurrences(of: "\r", with: "\n")
        let characters = Array(normalized)
        var rows: [[String]] = []
        var row: [String] = []
        var field = ""
        var inQuotes = false
        var index = 0

        func endField() {
            row.append(field)
            field = ""
        }
        func endRow() {
            endField()
            rows.append(row)
            row = []
        }

        while index < characters.count {
            let character = characters[index]
            if inQuotes {
                if character == "\"" {
                    if index + 1 < characters.count, characters[index + 1] == "\"" {
                        field.append("\"")
                        index += 1
                    } else {
                        inQuotes = false
                    }
                } else {
                    field.append(character)
                }
            } else if character == "\"", field.isEmpty {
                inQuotes = true
            } else if character == "," {
                endField()
            } else if character == "\n" {
                endRow()
            } else if character != "\r" {
                field.append(character)
            }
            index += 1
        }
        if !field.isEmpty || !row.isEmpty {
            endRow()
        }
        return rows
    }
}

enum CountriesCSVError: LocalizedError {
    case invalidUTF8
    case emptyFile
    case missingColumn(String)

    var errorDescription: String? {
        switch self {
        case .invalidUTF8:
            "countries.csv is not valid UTF-8"
        case .emptyFile:
            "countries.csv is empty"
        case let .missingColumn(column):
            "countries.csv is missing required column '\(column)'"
        }
    }
}
