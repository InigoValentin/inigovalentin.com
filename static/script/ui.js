function openMessage(){
    document.getElementById('message_cover').style.display = 'block';
    document.getElementById('message_cover').style.opacity = 0.5;
    document.getElementById('message').style.display = 'block';
    document.getElementById('message').style.opacity = 1;
}

function closeMessage(){
    document.getElementById('message_cover').style.display = 'none';
    document.getElementById('message_cover').style.opacity = 0;
    document.getElementById('message').style.display = 'none';
    document.getElementById('message').style.opacity = 0;
}

function setLanguage(lang){
    document.cookie = "language=" + lang + ";path=/;max-age=31536000";
    location.reload();
}

function sendMessage(){
    const form = document.querySelector('#message_form');
    const fd = new FormData(form);
    const name = fd.get('name') ?? '';
    const email = fd.get('email') ?? '';
    const text = fd.get('message') ?? '';
    const lang = fd.get('lang') ?? '';
    fetch("/api/messages/", {
        method: "POST",
        body: JSON.stringify({
            name: name,
            email: email,
            text: text,
            lang: lang
        }),
        headers: {"Content-Type": "application/json"}
    })
    .then((response) => response.json())
    .then((json) => console.log(json))
}