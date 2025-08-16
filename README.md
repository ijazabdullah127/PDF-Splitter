# PDF Page Splitter - Professional Edition

A modern, professional PDF splitting application with a beautiful GUI that allows you to efficiently split multi-page PDF documents into individual pages with custom naming and preview functionality.

![PDF Page Splitter](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange.svg)

## 🌟 Features

### Core Functionality
- **PDF Preview**: View thumbnail previews of each page before splitting
- **Selective Page Splitting**: Choose which specific pages to extract using checkboxes
- **Custom Naming**: Customize the filename for each extracted page
- **Batch Processing**: Split multiple pages at once with different names
- **File Validation**: Automatic validation of filenames and file existence checks

### User Interface
- **Modern Dark Theme**: Professional dark interface with teal accents
- **Responsive Layout**: Two-panel design with controls on the left and preview on the right
- **Smooth Scrolling**: Mouse wheel support throughout the interface
- **Visual Feedback**: Clear status indicators and progress feedback
- **Portfolio Quality**: Professional appearance suitable for showcasing

### Technical Features
- **Efficient Processing**: Uses PyPDF2 for fast PDF manipulation
- **Pure Python**: No external binary dependencies required
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Memory Efficient**: Optimized for handling large PDF files

## 📋 Requirements

### System Requirements
- Python 3.7 or higher
- Windows 10/11, macOS 10.14+, or Linux (Ubuntu 18.04+)
- Minimum 4GB RAM recommended
- 100MB free disk space

### Python Dependencies
```
PyPDF2==3.0.1
Pillow>=8.0.0
PyMuPDF>=1.20.0
```

## 🚀 Installation

### Method 1: Quick Setup
1. **Clone or download** this repository
2. **Install dependencies**:
   ```bash
   pip install PyPDF2 Pillow PyMuPDF
   ```
3. **Run the application**:
   ```bash
   python pdf_splitter.py
   ```

### Method 2: Virtual Environment (Recommended)
1. **Create virtual environment**:
   ```bash
   python -m venv pdf_splitter_env
   ```

2. **Activate virtual environment**:
   - Windows: `pdf_splitter_env\Scripts\activate`
   - macOS/Linux: `source pdf_splitter_env/bin/activate`

3. **Install dependencies**:
   ```bash
   pip install PyPDF2 Pillow PyMuPDF
   ```

4. **Run the application**:
   ```bash
   python pdf_splitter.py
   ```

## 📖 Usage Guide

### Step-by-Step Instructions

#### 1. Launch the Application
```bash
python pdf_splitter.py
```

#### 2. Select PDF File
- Click **"📄 Select PDF File"** button
- Choose your multi-page PDF document
- The application will automatically load and display page previews

#### 3. Choose Output Directory
- Click **"📁 Select Output Directory"** button
- Select where you want to save the split pages

#### 4. Select Pages to Split
- **Individual Selection**: Use checkboxes next to each page
- **Quick Selection**: Use "✓ Select All" or "✗ Deselect All" buttons
- **Default**: All pages are selected by default

#### 5. Customize Filenames
- Each selected page has an editable filename field
- **Default naming**: `page_1.pdf`, `page_2.pdf`, etc.
- **Custom naming**: Enter any desired filename (must end with `.pdf`)

#### 6. Split the PDF
- Click **"✂️ Split Selected Pages"** button
- The application will process only the selected pages
- Success message will confirm completion

### Example Workflow
```
1. Select: "document.pdf" (5 pages)
2. Choose output: "C:\Users\YourName\Desktop\Split_Pages"
3. Select pages: 1, 3, and 5 (uncheck pages 2 and 4)
4. Rename: 
   - Page 1 → "introduction.pdf"
   - Page 3 → "methodology.pdf" 
   - Page 5 → "conclusion.pdf"
5. Click "Split Selected Pages"
6. Result: 3 files saved to the output directory
```

## 🎨 Interface Overview

### Left Panel - Controls
- **File Selection**: PDF input and output directory selection
- **Quick Selection**: Select/deselect all pages at once
- **Split Button**: Execute the splitting operation

### Right Panel - Preview
- **Page Cards**: Visual preview of each page with checkbox and naming
- **Scrollable Area**: Navigate through all pages easily
- **Real-time Updates**: Immediate feedback on selections

## ⚙️ Configuration

### Customizing the Interface
The application uses a modern dark theme with the following color scheme:
- **Background**: Dark navy (`#0f1419`)
- **Cards**: Lighter dark (`#1a202c`)
- **Accent**: Teal (`#00d4aa`)
- **Secondary**: Purple (`#6c5ce7`)

### File Naming Rules
- Filenames must end with `.pdf`
- Cannot be empty
- Special characters are allowed but avoid: `< > : " | ? * \`
- Maximum filename length: 255 characters

## 🔧 Troubleshooting

### Common Issues

#### "No module named 'fitz'" Error
**Solution**: Install PyMuPDF
```bash
pip install PyMuPDF
```

#### "Cannot access attribute 'get_pixmap'" Warning
**Note**: This is a Pylance type checking warning and doesn't affect functionality. The application works correctly despite this warning.

#### Checkboxes Not Working
**Solution**: This has been fixed in the latest version. Ensure you're using the most recent code.

#### Split Button Disabled
**Cause**: Missing PDF file or output directory
**Solution**: Ensure both PDF file and output directory are selected

#### Large PDF Files Loading Slowly
**Solution**: This is normal for large files. The application optimizes preview generation but may take time for very large documents.

### Performance Tips
- **Large PDFs**: Allow extra time for preview generation
- **Memory Usage**: Close other applications when processing very large files
- **File Paths**: Avoid very long file paths (>260 characters on Windows)

## 🏗️ Technical Architecture

### Core Components
- **GUI Framework**: Tkinter with custom styling
- **PDF Processing**: PyPDF2 for splitting, PyMuPDF for preview generation
- **Image Handling**: Pillow for image processing and display

### File Structure
```
pdf_splitter.py          # Main application file
README.md               # This documentation
requirements.txt        # Python dependencies (optional)
```

### Key Classes and Methods
- `PDFSplitterApp`: Main application class
- `setup_styles()`: GUI styling configuration
- `load_pdf_pages()`: PDF preview generation
- `split_pdf()`: Core splitting functionality

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Code Style
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings for new functions
- Maintain the existing GUI styling consistency

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

## 🙏 Acknowledgments

- **PyPDF2**: For efficient PDF manipulation
- **PyMuPDF**: For high-quality PDF preview generation
- **Pillow**: For image processing capabilities
- **Tkinter**: For the GUI framework

## 📞 Support

For issues, questions, or contributions:
1. Check the troubleshooting section above
2. Review existing issues in the repository
3. Create a new issue with detailed information
4. Include your Python version and operating system

---

**Made with ❤️ for efficient PDF processing**