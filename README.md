# 🌿 Florence

*Un assistant IA bienveillant pour les étudiants en soins infirmiers*
*A caring AI assistant for nursing students*

---

## 🇫🇷 Français

### À propos

Florence est un chatbot pédagogique conçu pour accompagner les étudiants en soins infirmiers dans leurs révisions. Le projet porte le nom de **Florence Nightingale**, fondatrice des soins infirmiers modernes — une figure historique trop peu évoquée dans les formations actuelles.

### Pourquoi ce projet ?

Les études en soins infirmiers sont reconnues comme particulièrement exigeantes, avec des taux de burnout et d'abandon élevés chez les étudiants. Florence est née d'une conviction simple : un accompagnement pédagogique accessible, patient et bienveillant peut faire une différence, même minime, dans ce parcours difficile.

Ce projet reste à ce stade un **prototype fictif et un projet de portfolio**, mais il répond à une problématique bien réelle.

### Ce que Florence peut faire

- 📚 Réviser des notions de cours (anatomie, pharmacologie, sémiologie...)
- ❓ Proposer des quiz avec feedback explicatif
- 🩺 Soumettre des cas cliniques fictifs à résoudre
- 💡 Expliquer des concepts complexes avec des analogies simples
- 💙 Adapter son ton face au découragement ou au stress de révision

Florence ne donne jamais directement les réponses : elle guide par le questionnement, à la manière d'un mentor expérimenté.

⚠️ Florence ne remplace ni un formateur, ni un professionnel de santé.

### Stack technique

- **Python**
- **Streamlit** — interface web
- **API Anthropic (Claude)** — moteur conversationnel
- **python-dotenv** — gestion sécurisée des clés API

### Installation

```bash
git clone https://github.com/ttokiinocode-a11y/Florence.git
cd Florence

python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux

pip install -r requirements.txt
```

Crée un fichier `.env` à partir du modèle fourni :

```bash
cp .env.example .env
```

Puis ajoute ta propre clé API Anthropic dans `.env` :

```
ANTHROPIC_API_KEY=ta-clé-ici
```

### Lancer l'application

```bash
streamlit run app.py
```

---

## 🇬🇧 English

### About

Florence is an educational chatbot designed to support nursing students in their studies. The project is named after **Florence Nightingale**, the founder of modern nursing — a historical figure too rarely mentioned in current training programs.

### Why this project?

Nursing studies are widely recognized as particularly demanding, with high rates of burnout and dropout among students. Florence was born from a simple belief: accessible, patient, and caring educational support can make a difference, even a small one, in this difficult journey.

At this stage, this project remains a **fictional prototype and portfolio piece**, but it addresses a very real problem.

### What Florence can do

- 📚 Review course material (anatomy, pharmacology, semiology...)
- ❓ Offer quizzes with explanatory feedback
- 🩺 Provide fictional clinical cases to solve
- 💡 Explain complex concepts through simple analogies
- 💙 Adapt its tone when a student feels discouraged or stressed

Florence never gives direct answers: she guides through questioning, like an experienced mentor would.

⚠️ Florence is not a substitute for a real instructor or healthcare professional.

### Tech stack

- **Python**
- **Streamlit** — web interface
- **Anthropic API (Claude)** — conversational engine
- **python-dotenv** — secure API key management

### Installation

```bash
git clone https://github.com/ttokiinocode-a11y/Florence.git
cd Florence

python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux

pip install -r requirements.txt
```

Create a `.env` file from the provided template:

```bash
cp .env.example .env
```

Then add your own Anthropic API key in `.env`:

```
ANTHROPIC_API_KEY=your-key-here
```

### Running the app

```bash
streamlit run app.py
```

---

## 📁 Structure du projet / Project structure

```
Florence/
│
├── app.py          → Interface Streamlit / Streamlit interface
├── florence.py      → Personnalité et logique du chatbot / Chatbot personality and logic
├── api.py           → Communication avec l'API Anthropic / Anthropic API communication
├── config.py         → Gestion de la clé API / API key management
├── .env.example      → Modèle de configuration / Configuration template
└── requirements.txt  → Dépendances Python / Python dependencies
```

---

*Développé par Ttokii dans le cadre d'un portfolio en développement IA appliqué à la santé.*
*Developed by Ttokii as part of a healthcare-focused AI development portfolio.*
