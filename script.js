const micBtn = document.getElementById('micBtn');
const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();

micBtn.onclick = () => {
    recognition.start();
    document.getElementById('status').innerText = "Listening...";
};

recognition.onresult = async (event) => {
    const transcript = event.results[0][0].transcript;
    document.getElementById('transcript').innerText = "You: " + transcript;
    
    // Send to Backend
    const response = await fetch('http://127.0.0.1:5000/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ text: transcript })
    });
    
    const data = await response.json();
    
    // Play the Murf AI Voice
    const audio = new Audio("data:audio/mp3;base64," + data.audio);
    audio.play();
    document.getElementById('status').innerText = "CareVoice is speaking...";
};