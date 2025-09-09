# Chess Opening Book Tool (mover.py)

An interactive chess opening book tool that helps players navigate opening variations using pre-loaded JSON move data.

## Features

- Interactive session for both White and Black players
- Suggests moves based on opening book data
- Allows deviation from book suggestions
- Handles move validation and book line endings

## Requirements

- Python 3.x
- JSON files containing chess opening data in the `moves/` directory

## Usage

Run the tool:
```bash
python3 mover.py
```

The program will:
1. Ask if you're playing White or Black
2. Guide you through the opening moves
3. Suggest book moves based on your opponent's responses
4. Allow you to accept suggestions (press Enter) or play alternative moves

## JSON Data Format

The tool expects JSON files in the `moves/` directory with this structure:
```json
{
  "move": "e4",
  "children": [
    {
      "move": "e5",
      "children": [...]
    }
  ]
}
```

## Configuration

Modify the `JSON_DIR` variable to change the directory containing your opening book files:
```python
JSON_DIR = "moves"  # Change this path as needed
```

## How It Works

1. **Loading**: Reads all JSON files from the moves directory into a forest structure
2. **Navigation**: Traverses the move tree based on player input
3. **Suggestions**: Recommends the most common reply (first child in sorted order)
4. **Flexibility**: Allows players to deviate from book moves when desired

## License

This project is open source. Feel free to modify and distribute according to your needs.

## Contributing

Contributions welcome! Areas for improvement:
- Additional opening databases
- Simple UI
- Mobile/web versions
