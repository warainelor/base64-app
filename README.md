# Base64 Encoder/Decoder Web Application

A simple web application built with Python and Flask that allows you to encode text to Base64 and decode Base64 strings back to text.

## Features

- Encode plain text to Base64
- Decode Base64 strings to plain text
- User-friendly interface with tabbed navigation
- Copy result to clipboard functionality
- Configurable through environment variables

## Requirements

- Python 3.6+
- Flask
- python-dotenv

## Installation

1. Clone this repository or navigate to the project directory
2. Install the required packages:
   ```bash
   pip install flask python-dotenv
   ```

## Configuration

The application uses environment variables for configuration, which are loaded from the `.env` file:

- `FLASK_DEBUG`: Enable/disable debug mode (True/False)
- `FLASK_HOST`: Host address to run the server (default: 0.0.0.0)
- `FLASK_PORT`: Port number to run the server (default: 3000)

## Running the Application

1. Make sure you have Python and the required packages installed
2. Navigate to the project directory
3. Run the application:
   ```bash
   python app.py
   ```
4. Open your web browser and go to `http://localhost:3000`

## Project Structure

```
base64/
├── app.py                # Main Flask application
├── .env                  # Environment variables configuration
├── README.md             # This file
└── templates/
    └── index.html        # HTML template for the web interface
```

## Usage

1. To encode text:
   - Select the "Encode to Base64" tab
   - Enter the text you want to encode
   - Click the "Encode" button
   - The Base64 encoded string will appear in the result area
   - Use the "Copy Result" button to copy the encoded string to clipboard

2. To decode Base64:
   - Select the "Decode from Base64" tab
   - Enter the Base64 string you want to decode
   - Click the "Decode" button
   - The decoded text will appear in the result area
   - Use the "Copy Result" button to copy the decoded text to clipboard

## License

This project is open source and available under the MIT License.