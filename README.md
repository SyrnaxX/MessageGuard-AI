<div align="center">

<img src="assets/banner.svg" alt="MessageGuard AI – Message & URL Threat Analysis" width="100%"/>

<br/>

### Think before you click.

**MessageGuard AI** is an ML-powered **phishing and spam detection** system. It analyses a message and the links inside it using NLP and classical Machine Learning, then combines the signals into one clear result. Built with **Python**, **scikit-learn**, **NLTK** and **Streamlit**.

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-154F5B?style=for-the-badge)

</div>

<br/>

<p align="center">
  <img src="assets/screenshot-1.png" alt="MessageGuard AI home screen" width="92%"/>
  <br/>
  <sub><b>The MessageGuard AI interface</b></sub>
</p>

<!-- TODO: replace screenshot-1.png with the real filename of your best screenshot -->

---

## 📖 Introduction

Messages often carry more than text. They carry links, and a harmless-looking sentence can hide a risky URL. **MessageGuard AI** looks at both:

- 📝 the **message text**, processed with NLP and classified by text models, and
- 🔗 the **URLs inside it**, broken into features and checked by a dedicated URL model.

A **decision engine** then combines these signals into the final result shown in the Streamlit app.

> **Good to know:** this project uses classical Machine Learning (TF-IDF with Naive Bayes, Logistic Regression and Random Forest). It does not use Deep Learning, LLMs or Generative AI.

---

## ✨ Key Features

| | Feature | Details |
|---|---|---|
| 🎣 | **Phishing and spam detection** | Checks messages for phishing and spam signals. |
| 🧹 | **Text preprocessing** | Cleans messages with NLTK stopword removal and lemmatisation. |
| 🔗 | **URL extraction** | Finds links inside a message. |
| 🧬 | **URL feature extraction** | Breaks URLs into features using `urlparse` and regular expressions. |
| 📐 | **TF-IDF features** | Turns cleaned text into weighted numerical vectors. |
| 🤖 | **Multiple models** | Naive Bayes and Logistic Regression for text, Random Forest for URLs. |
| ⚖️ | **Decision engine** | Combines the model outputs into one final result. |
| 🧱 | **Modular design** | A reusable `MessageGuardPredictor` class that loads saved models from `artifacts/`. |
| 🖥️ | **Streamlit interface** | A simple web app to check messages. |

---

## 🖼️ Application Screenshots

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/screenshot-1.png" alt="Home screen" width="100%"/>
      <br/><sub><b>Home screen</b><br/>Paste a message to analyse.</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/screenshot-2.png" alt="Analysis result" width="100%"/>
      <br/><sub><b>Analysis result</b><br/>The combined result for a message.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/screenshot-3.png" alt="Link analysis" width="100%"/>
      <br/><sub><b>Link analysis</b><br/>Messages that contain URLs are checked by the URL model.</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/screenshot-4.png" alt="Another example" width="100%"/>
      <br/><sub><b>Another example</b><br/>A second message checked in the app.</sub>
    </td>
  </tr>
</table>

<!-- TODO: replace screenshot-1..4.png with your real filenames, and fix the captions to match what each screenshot shows -->

---

<img src="assets/strip-pipeline.svg" alt="From raw message to final result" width="100%"/>

## 🧠 How It Works

1. **Read the message.** The app takes the message text, including any links in it.
2. **Preprocess.** The text is cleaned with NLTK (stopwords removed, words lemmatised) and URLs are extracted.
3. **Extract features.** Cleaned text is vectorised with TF-IDF. Each URL is turned into numerical features.
4. **Predict.** The text models and the URL model each produce their own prediction.
5. **Decide.** The decision engine combines the model outputs into the final result.

The trained models and the TF-IDF vectoriser are loaded from the `artifacts/` folder, so the app never has to retrain.

---

<img src="assets/strip-models.svg" alt="Models and decision engine" width="100%"/>

## 🤖 The Models

| Model | Works on | Role |
|---|---|---|
| **Naive Bayes** | TF-IDF text features | Fast text classifier that works well with word counts. |
| **Logistic Regression** | TF-IDF text features | Linear text classifier that gives a probability-style score. |
| **Random Forest** | URL features | Looks at the structure of links rather than the message words. |
| **Decision engine** | Model outputs | Combines everything into one final result. |

Using several models lets each one look at a different kind of evidence, so the final result does not depend on a single signal.

---

<img src="assets/strip-url.svg" alt="Looking inside a link" width="100%"/>

## 🔗 URL Feature Extraction

A link is more than an address. Python's `urlparse` splits it into parts such as the **scheme**, **domain**, **path** and **query**, and regular expressions pick out additional patterns. Those values become the numerical features that the URL model learns from.

> The link in the animation above is an illustrative example, not a real data sample.

---

## 🛠️ Technology Stack

| Layer | Tools |
|---|---|
| **Language** | Python |
| **NLP** | NLTK (stopwords, lemmatiser) |
| **Feature extraction** | TF-IDF (scikit-learn), `urlparse`, regular expressions |
| **Models** | Naive Bayes, Logistic Regression, Random Forest (scikit-learn) |
| **Web interface** | Streamlit |

---

## 📁 Project Folder Structure

```
MessageGuard-AI/
├── .streamlit/         # Streamlit configuration
├── artifacts/          # Saved TF-IDF vectoriser and trained models
├── assets/             # Screenshots and animated README banners
├── frontend/           # Streamlit application
├── notebooks/          # Notebooks used to develop and train the models
├── src/                # Predictor, preprocessing, URL feature extraction and decision logic
├── .gitignore
├── README.md
└── requirements.txt    # Python dependencies
```

| Folder | Purpose |
|---|---|
| `src/` | The core ML code, including the `MessageGuardPredictor` class. |
| `artifacts/` | The saved vectoriser and trained models that the app loads at start-up. |
| `frontend/` | The Streamlit interface. |
| `notebooks/` | Experiments and model training. |
| `.streamlit/` | Streamlit settings for the app. |

---

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/SyrnaxX/MessageGuard-AI.git
cd MessageGuard-AI
```

**2. Create a virtual environment** *(recommended)*

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Download the NLTK data** *(needed for stopwords and the lemmatiser; skip if the code downloads it automatically)*

```bash
python -m nltk.downloader stopwords wordnet
```

<!-- TODO: confirm the exact NLTK resources the code uses -->

---

## ▶️ How to Run the Application

Run this from the project root so the `.streamlit` settings are picked up:

```bash
streamlit run frontend/app.py
```

<!-- TODO: replace frontend/app.py with the real name of the Streamlit file inside frontend/ -->

Streamlit will print a local address (usually `http://localhost:8501`). Open it in your browser.

---

## 🚀 Future Improvements

- [ ] Deploy the app online (for example on Streamlit Community Cloud).
- [ ] Add evaluation results for each model and for the combined decision.
- [ ] Expand the training data for both text and URLs.
- [ ] Add automated tests for preprocessing and feature extraction.
- [ ] Show per-model scores and the reasoning behind each result.
- [ ] Support batch checking of many messages at once.

---

## 🎓 Learning Outcomes

- Building an **NLP preprocessing** pipeline with NLTK.
- Turning text into features with **TF-IDF**.
- Training and comparing **Naive Bayes, Logistic Regression and Random Forest** models.
- Engineering features from raw **URLs** with `urlparse` and regular expressions.
- Combining several models with a **decision engine**.
- Structuring a project into reusable modules (`src/`) and saved artifacts (`artifacts/`).
- Shipping an ML model inside an interactive **Streamlit** app.

---

## 👤 Author

**Dheeraj**
GitHub: [@SyrnaxX](https://github.com/SyrnaxX)

## 🙏 Acknowledgements

- [Streamlit](https://streamlit.io/) for the app framework.
- [scikit-learn](https://scikit-learn.org/) for TF-IDF and the models.
- [NLTK](https://www.nltk.org/) for text processing tools.

<br/>

<img src="assets/footer-shield.svg" alt="Think before you click." width="100%"/>

<p align="center"><sub>If you like this project, consider giving it a ⭐</sub></p>
