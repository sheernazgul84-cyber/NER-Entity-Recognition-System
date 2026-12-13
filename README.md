
# Named Entity Recognition (NER) System

## 1. Introduction

This project is a Named Entity Recognition (NER) system developed using a pretrained BERT model from Hugging Face.

The system automatically identifies important named entities from text, such as person names, organizations, locations, and miscellaneous entities.

## 2. Project Objectives

- Automatically identify named entities from text.
- Recognize people, organizations, and locations.
- Use a fine-tuned BERT model for entity recognition.
- Provide a simple web interface for users.

## 3. Technologies Used

- Python
- Google Colab
- Hugging Face Transformers
- BERT
- PyTorch
- Gradio
- GitHub

## 4. Entity Types

The model recognizes these entity categories:

| Entity | Meaning | Example |
|---|---|---|
| PER | Person | Ali |
| ORG | Organization | Microsoft |
| LOC | Location | Karachi |
| MISC | Miscellaneous | English |

## 5. Project Structure

NER-Entity-Recognition-System/
- app.py
- requirements.txt
- README.md
- .gitignore

## 6. Installation

First, clone this repository:

    git clone https://github.com/sheernaz/NER-Entity-Recognition-System.git

Move into the project folder:

    cd NER-Entity-Recognition-System

Install the required libraries:

    pip install -r requirements.txt

## 7. Model Information

The application uses a fine-tuned BERT model hosted on Hugging Face.

Model ID:

    sheernaz/bert-ner-conll2003

Replace sheernaz with your actual Hugging Face username.

## 8. Run the Application

Run the following command:

    python app.py

The Gradio interface will open in your browser.

## 9. Example

Input:

Ali works at Microsoft in Karachi.

The system may identify:

- Ali - Person
- Microsoft - Organization
- Karachi - Location

## 10. Limitations

The model is trained on the CoNLL-2003 dataset. Its main entity categories are Person, Organization, Location, and Miscellaneous.

It may not reliably identify dates, phone numbers, email addresses, or other specialized information.

## 11. Future Improvements

- Improve model accuracy.
- Support more entity categories.
- Add document and file upload functionality.
- Deploy the application online.

## 12. Author

Developed as a Named Entity Recognition project.
