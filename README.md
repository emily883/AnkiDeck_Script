# Anki Deck Generator

A professional Python script that generates Anki-compatible XML deck files from structured JSON data. This tool allows you to create custom Anki decks with organized card groups and tags.

## Features

- **Flexible JSON Structure**: Organize cards in groups with shared tags
- **Multiple Tags Support**: Assign one or multiple tags to card groups
- **XML Escaping**: Automatically handles special characters in card content
- **Data Validation**: Comprehensive validation of JSON structure
- **Error Handling**: Robust error handling with clear error messages
- **Type Safety**: Full type hints for better code quality

## Requirements

- Python 3.7 or higher

## Installation

No additional dependencies required. The script uses only Python standard library.

## Usage

### Basic Usage

Run the script with default settings:

```bash
python generate_deck.py
```

This will:
- Read from `words_example.json` (default input file)
- Generate `deck.xml` (default output file)

### Custom Input/Output Files

Specify custom input and output files:

```bash
python generate_deck.py input.json output.xml
```

**Arguments:**
1. `input.json` - Path to your JSON file (optional, defaults to `words_example.json`)
2. `output.xml` - Path for the generated XML file (optional, defaults to `deck.xml`)

## JSON Structure

The JSON file must follow this structure:

```json
{
    "deckname": "Your Deck Name",
    "cards": [
        {
            "tag": ["tag1", "tag2"],
            "cards": [
                {
                    "front": "Question or front text",
                    "back": "Answer or back text"
                },
                {
                    "front": "Another question",
                    "back": "Another answer"
                }
            ]
        },
        {
            "tag": ["single-tag"],
            "cards": [
                {
                    "front": "Question",
                    "back": "Answer"
                }
            ]
        }
    ]
}
```

### Structure Details

- **`deckname`** (string, optional): Name of the deck. Defaults to "Anki_Deck" if not provided.
- **`cards`** (array, required): Array of card groups.
  - Each group contains:
    - **`tag`** (string or array, optional): One or multiple tags for all cards in this group. Can be a single string or an array of strings.
    - **`cards`** (array, required): Array of card objects.
      - Each card object contains:
        - **`front`** (string): Front side of the card
        - **`back`** (string): Back side of the card

### Example

See `words_example.json` for a complete example with multiple card groups and tags.

## Output

The script generates an XML file compatible with Anki. The output includes:

- Deck name
- Card fields (Front and Back)
- All cards with their respective tags
- Proper XML escaping for special characters

### Example Output

```
✓ Deck generated successfully: deck.xml
  Total cards: 10
```

## Project Structure

```
.
├── generate_deck.py      # Main script
├── words_example.json    # Example JSON file with sample cards
├── deck.xml             # Generated output file
└── README.md            # This file
```

## Code Architecture

The script is organized into several classes:

- **`AnkiCard`**: Represents a single Anki card with front, back, and tags
- **`DeckGenerator`**: Handles deck generation from JSON data
- **`DeckValidator`**: Validates JSON structure before processing

## Error Handling

The script provides clear error messages for:

- Missing or invalid JSON files
- Invalid JSON structure
- Missing required fields
- File I/O errors

All errors are displayed on stderr with descriptive messages.

## Notes

- Tags can be specified as a single string or an array of strings
- Empty tags are automatically filtered out
- Cards with empty front and back are skipped
- XML special characters (`&`, `<`, `>`, `"`, `'`) are automatically escaped

## License

This project is open source and available for personal and educational use.
