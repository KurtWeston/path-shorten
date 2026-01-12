# path-shorten

Intelligently shorten long file paths for display in terminals and UIs while preserving context

## Features

- Abbreviate directory names while keeping first/last segments full (e.g., /home/user/projects/myapp/src/components -> ~/p/myapp/src/components)
- Configurable maximum path length with smart truncation
- Home directory substitution with tilde (~) for shorter paths
- Git-aware shortening that preserves repository root context
- Multiple abbreviation strategies: first-letter, vowel-removal, or custom patterns
- Preserve file extensions and important directory markers
- Batch processing from stdin for pipeline integration
- Color-coded output showing abbreviated vs full segments
- Handle edge cases: single-char dirs, hidden files, relative paths
- Option to keep N leading and trailing segments unabbreviated

## How to Use

Use this project when you need to:

- Quickly solve problems related to path-shorten
- Integrate python functionality into your workflow
- Learn how python handles common patterns

## Installation

```bash
# Clone the repository
git clone https://github.com/KurtWeston/path-shorten.git
cd path-shorten

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Built With

- python

## Dependencies

- `click`

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
