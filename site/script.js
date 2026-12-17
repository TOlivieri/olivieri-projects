// The official Toki Pona words from the pu book (full list)
const allTokiPonaWords = [
    "a", "akesi", "ala", "alasa", "ale", "anpa", "ante", "anu", "awen",
    "e", "en", "esun", "ijo", "ike", "ilo", "insa", "kala", "kama", "kasi",
    "ken", "kepeken", "kili", "kin", "kipisi", "kiwen", "ko", "kon", "kule", "kulupu",
    "kute", "la", "lape", "laso", "lawen", "leko", "len", "lete", "li", "lili",
    "linja", "lipu", "loje", "lon", "luka", "lukin", "lupa", "ma", "mama", "mani",
    "meli", "mi", "mije", "moku", "moli", "monsi", "mu", "mun", "musi", "mute",
    "nanpa", "nasa", "nasin", "nena", "ni", "nimi", "noka", "o", "oko", "olin",
    "ona", "open", "pakala", "pali", "palisa", "pan", "pana", "pi", "pilin", "pimeja",
    "pini", "pipi", "poka", "poki", "pona", "pu", "sama", "seli", "selo", "seme",
    "sewi", "sijelo", "sike", "sin", "sina", "sinpin", "sitelen", "sona", "soweli", "suno",
    "supa", "suli", "suwi", "tan", "taso", "tawa", "telo", "tenpo", "toki", "tomo",
    "tu", "unpa", "uta", "utala", "walo", "wan", "waso", "wawa", "weka", "wile"
];

// Words considered as particles in Toki Pona for separate display
const particleWords = ["li", "e", "la", "pi", "o", "en", "anu"];

// Filter out particles to get the main word list for autocompletion
const nonParticleWords = allTokiPonaWords.filter(word => !particleWords.includes(word));

// Challenge sentences data (reintroduced)
const challengeSentences = [
    { english: "The good person talks.", tokiPona: "jan pona li toki" },
    { english: "I want to eat fruit.", tokiPona: "mi wile moku kili" },
    { english: "The big animal is good.", tokiPona: "soweli suli li pona" },
    { english: "You see the water.", tokiPona: "sina lukin telo" },
    { english: "The house is big.", tokiPona: "tomo li suli" },
    { english: "She is a small bird.", tokiPona: "ona li waso lili" },
    { english: "We like the light.", tokiPona: "mi mute olin suno" },
    { english: "My mind is good.", tokiPona: "pilin mi li pona" },
    { english: "The food is hot.", tokiPona: "moku li seli" },
    { english: "The stone is hard.", tokiPona: "kiwen li wawa" },
    { english: "I am happy.", tokiPona: "mi pilin pona" },
    { english: "The dog runs.", tokiPona: "soweli li tawa" },
    { english: "The hand is one.", tokiPona: "luka li wan" },
    { english: "He sees the sun.", tokiPona: "ona lukin suno" }
];

let currentChallengeIndex = -1; // Tracks the index of the current challenge sentence

// Get elements from the HTML (updated to include challenge elements)
const englishSentenceDisplay = document.getElementById('english-sentence-display'); // Reintroduced
const sentenceDisplay = document.getElementById('sentence');
const particleWordsContainer = document.getElementById('particle-words-container');
const wordInput = document.getElementById('word-input');
const autocompleteSuggestions = document.getElementById('autocomplete-suggestions');
const clearButton = document.getElementById('clear-button');
const hintButton = document.getElementById('hint-button'); // New
const checkButton = document.getElementById('check-button'); // Reintroduced
const nextButton = document.getElementById('next-button');   // Reintroduced
const feedbackMessage = document.getElementById('feedback-message'); // Reintroduced

let currentSuggestionIndex = -1; // To track selected suggestion for keyboard navigation

// Function to add a word to the sentence
function addWordToSentence(word) {
    let currentSentence = sentenceDisplay.textContent;

    // Add a space if the sentence isn't empty AND the last character isn't already a space
    if (currentSentence.length > 0 && currentSentence[currentSentence.length - 1] !== ' ') {
        currentSentence += ' ';
    }
    currentSentence += word;
    sentenceDisplay.textContent = currentSentence;

    // Clear feedback when user starts typing/adding words
    feedbackMessage.textContent = '';
    feedbackMessage.className = '';
}

// Function to clear the user's sentence, input field, and feedback
function clearSentence() {
    sentenceDisplay.textContent = '';
    wordInput.value = ''; // Clear input as well
    autocompleteSuggestions.innerHTML = ''; // Clear suggestions
    currentSuggestionIndex = -1; // Reset selection
    feedbackMessage.textContent = 'Build the Toki Pona sentence!';
    feedbackMessage.className = 'info'; // Reset feedback to info state

    // Ensure action buttons are in the correct state for a new attempt
    checkButton.style.display = 'inline-block';
    hintButton.style.display = 'inline-block';
    nextButton.style.display = 'none';
    wordInput.focus(); // Keep focus on the input
}

// Function to generate the particle word buttons
function generateParticleButtons() {
    particleWords.forEach(word => {
        const button = document.createElement('button');
        button.textContent = word;
        button.classList.add('word-button');
        button.addEventListener('click', () => {
            addWordToSentence(word);
            wordInput.focus();
            wordInput.value = '';
            autocompleteSuggestions.innerHTML = '';
            currentSuggestionIndex = -1;
        });
        particleWordsContainer.appendChild(button);
    });
}

// Function to add a word from a suggestion (either clicked or chosen via Enter)
function addWordFromSuggestion(word) {
    addWordToSentence(word);
    wordInput.value = '';
    autocompleteSuggestions.innerHTML = '';
    currentSuggestionIndex = -1;
    wordInput.focus();
}

// --- Autocompletion Logic (same as before) ---

wordInput.addEventListener('input', () => {
    const inputText = wordInput.value.toLowerCase().trim();
    autocompleteSuggestions.innerHTML = '';
    currentSuggestionIndex = -1;

    if (inputText.length === 0) {
        return;
    }

    const filteredWords = nonParticleWords.filter(word => word.startsWith(inputText));

    filteredWords.slice(0, 10).forEach((word, index) => {
        const suggestionDiv = document.createElement('div');
        suggestionDiv.textContent = word;
        suggestionDiv.classList.add('suggestion-item');
        suggestionDiv.dataset.index = index;
        suggestionDiv.addEventListener('click', () => addWordFromSuggestion(word));
        autocompleteSuggestions.appendChild(suggestionDiv);
    });
});

wordInput.addEventListener('keydown', (event) => {
    const suggestions = autocompleteSuggestions.querySelectorAll('.suggestion-item');
    if (suggestions.length === 0) return;

    if (event.key === 'ArrowDown') {
        event.preventDefault();
        currentSuggestionIndex = (currentSuggestionIndex + 1) % suggestions.length;
        highlightSuggestion(suggestions, currentSuggestionIndex);
    } else if (event.key === 'ArrowUp') {
        event.preventDefault();
        currentSuggestionIndex = (currentSuggestionIndex - 1 + suggestions.length) % suggestions.length;
        highlightSuggestion(suggestions, currentSuggestionIndex);
    } else if (event.key === 'Enter') {
        event.preventDefault();
        if (currentSuggestionIndex !== -1) {
            addWordFromSuggestion(suggestions[currentSuggestionIndex].textContent);
        } else {
            const exactMatch = allTokiPonaWords.find(word => word.toLowerCase() === wordInput.value.toLowerCase().trim());
            if (exactMatch) {
                addWordFromSuggestion(exactMatch);
            } else {
                wordInput.value = '';
                autocompleteSuggestions.innerHTML = '';
            }
        }
    } else if (event.key === 'Escape') {
        autocompleteSuggestions.innerHTML = '';
        wordInput.value = '';
        currentSuggestionIndex = -1;
    }
});

function highlightSuggestion(suggestions, index) {
    suggestions.forEach((item, idx) => {
        item.classList.toggle('selected', idx === index);
    });
    if (suggestions[index]) {
        suggestions[index].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }
}

document.addEventListener('click', (event) => {
    if (!autocompleteSuggestions.contains(event.target) && event.target !== wordInput) {
        autocompleteSuggestions.innerHTML = '';
        currentSuggestionIndex = -1;
    }
});


// --- Challenge/Hint/Check/Next Logic (reintroduced and integrated) ---

// Function to load a new challenge sentence
function loadNewChallenge() {
    let newIndex;
    do {
        newIndex = Math.floor(Math.random() * challengeSentences.length);
    } while (newIndex === currentChallengeIndex && challengeSentences.length > 1);
    currentChallengeIndex = newIndex;

    const challenge = challengeSentences[currentChallengeIndex];
    englishSentenceDisplay.textContent = challenge.english;

    clearSentence(); // Clear the user's input and feedback for the new challenge

    // Ensure buttons are in the correct state for a new challenge
    checkButton.style.display = 'inline-block';
    hintButton.style.display = 'inline-block';
    nextButton.style.display = 'none';
}

// Function to check the user's sentence
function checkSentence() {
    const userSentence = sentenceDisplay.textContent.trim().toLowerCase();
    const correctTokiPona = challengeSentences[currentChallengeIndex].tokiPona.toLowerCase().trim();

    if (userSentence === correctTokiPona) {
        feedbackMessage.textContent = 'Correct! pona tawa sina!';
        feedbackMessage.className = 'correct';
        checkButton.style.display = 'none'; // Hide check and hint, show next
        hintButton.style.display = 'none';
        nextButton.style.display = 'inline-block';
    } else {
        feedbackMessage.textContent = 'Incorrect. Try again!';
        feedbackMessage.className = 'incorrect';
    }
}

// Function to reveal the hint (the correct answer)
function revealHint() {
    const correctTokiPona = challengeSentences[currentChallengeIndex].tokiPona;
    sentenceDisplay.textContent = correctTokiPona;
    feedbackMessage.textContent = 'Here is the answer:';
    feedbackMessage.className = 'info'; // Use info style for hints

    checkButton.style.display = 'none'; // Hide check and hint, show next
    hintButton.style.display = 'none';
    nextButton.style.display = 'inline-block';
}


// --- Event Listeners for Challenge Buttons ---
clearButton.addEventListener('click', clearSentence); // Modified clearSentence for challenge context
hintButton.addEventListener('click', revealHint);     // New hint button listener
checkButton.addEventListener('click', checkSentence); // Reintroduced check button listener
nextButton.addEventListener('click', loadNewChallenge); // Reintroduced next button listener

// Initial setup when the page loads
generateParticleButtons(); // Create particle buttons on load
loadNewChallenge();       // Load the first challenge on start