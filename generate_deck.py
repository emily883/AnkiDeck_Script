"""
Anki Deck Generator
Generates XML files for importing into Anki from structured JSON files.
Made by Emily Cruz
"""

import json
import sys
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path


class AnkiCard:
    """Represents an Anki card with front, back, and tags."""
    
    def __init__(self, front: str, back: str, tags: List[str] = None):
        self.front = front.strip() if front else ""
        self.back = back.strip() if back else ""
        self.tags = tags if tags else []
    
    def to_xml(self) -> str:
        """Converts the card to Anki XML format."""
        tags_attr = f' tags="{self._format_tags()}"' if self.tags else ''
        return f"""        <card{tags_attr}>
            <text name="Front">{self._escape_xml(self.front)}</text>
            <text name="Back">{self._escape_xml(self.back)}</text>
        </card>
"""
    
    def _format_tags(self) -> str:
        """Formats tags as a space-separated string."""
        return ' '.join(str(tag).strip() for tag in self.tags if tag)
    
    @staticmethod
    def _escape_xml(text: str) -> str:
        """Escapes special XML characters."""
        if not text:
            return ""
        return (text.replace("&", "&amp;")
                   .replace("<", "&lt;")
                   .replace(">", "&gt;")
                   .replace('"', "&quot;")
                   .replace("'", "&apos;"))


class DeckGenerator:
    """Generates Anki decks from JSON data."""
    
    def __init__(self, deck_name: str = "Anki_Deck"):
        self.deck_name = deck_name
        self.cards: List[AnkiCard] = []
    
    def add_card_group(self, group_data: Dict[str, Any]) -> None:
        """Adds a group of cards with shared tags."""
        tags = self._normalize_tags(group_data.get('tag', []))
        cards_list = group_data.get('cards', [])
        
        if not cards_list:
            return
        
        for card_data in cards_list:
            if not isinstance(card_data, dict):
                continue
            
            front = card_data.get('front', '')
            back = card_data.get('back', '')
            
            if front or back:
                self.cards.append(AnkiCard(front, back, tags))
    
    def _normalize_tags(self, tags: Any) -> List[str]:
        """Normalizes tags to a list of strings."""
        if isinstance(tags, str):
            return [tags] if tags.strip() else []
        if isinstance(tags, list):
            return [str(tag).strip() for tag in tags if tag]
        return []
    
    def generate_xml(self) -> str:
        """Generates the complete deck XML."""
        cards_xml = ''.join(card.to_xml() for card in self.cards)
        
        return f"""        <deck name="{self._escape_xml(self.deck_name)}">
            <fields>
                <text lang="en-US" name="Front" sides="11"></text>
                <text lang="en-US" name="Back" sides="01"></text>
            </fields>
            <cards>
{cards_xml}            </cards>
        </deck>
"""
    
    @staticmethod
    def _escape_xml(text: str) -> str:
        """Escapes special XML characters."""
        return AnkiCard._escape_xml(text)


class DeckValidator:
    """Validates JSON data structure for decks."""
    
    @staticmethod
    def validate(data: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """
        Validates the JSON structure.
        Returns: (is_valid, error_message)
        """
        if not isinstance(data, dict):
            return False, "JSON must contain an object with 'deckname' and 'cards'"
        
        if 'cards' not in data:
            return False, "JSON must contain a 'cards' field"
        
        cards = data.get('cards')
        if not isinstance(cards, list):
            return False, "The 'cards' field must be an array"
        
        if not cards:
            return False, "The 'cards' field cannot be empty"
        
        for i, group in enumerate(cards):
            if not isinstance(group, dict):
                return False, f"Element {i} in 'cards' must be an object"
            
            if 'cards' not in group:
                return False, f"Element {i} in 'cards' must have a 'cards' field"
            
            cards_list = group.get('cards')
            if not isinstance(cards_list, list):
                return False, f"The 'cards' field of element {i} must be an array"
        
        return True, None


def load_json_file(file_path: str) -> Dict[str, Any]:
    """Loads and parses a JSON file."""
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"File is not a valid JSON: {e}")


def save_xml_file(content: str, file_path: str) -> None:
    """Saves XML content to a file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def process_deck(input_file: str, output_file: str) -> bool:
    """
    Processes a JSON file and generates the deck XML.
    Returns: True if successful, False otherwise.
    """
    try:
        data = load_json_file(input_file)
        
        is_valid, error_msg = DeckValidator.validate(data)
        if not is_valid:
            print(f"Validation error: {error_msg}", file=sys.stderr)
            return False
        
        deck_name = data.get('deckname', 'Anki_Deck')
        generator = DeckGenerator(deck_name)
        
        for group in data.get('cards', []):
            generator.add_card_group(group)
        
        if not generator.cards:
            print("Warning: No cards were generated", file=sys.stderr)
            return False
        
        xml_content = generator.generate_xml()
        save_xml_file(xml_content, output_file)
        
        print(f"✓ Deck generated successfully: {output_file}")
        print(f"  Total cards: {len(generator.cards)}")
        return True
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False


def main():
    """Main script function."""
    input_file = sys.argv[1] if len(sys.argv) > 1 else "words_example.json"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "deck.xml"
    
    success = process_deck(input_file, output_file)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
