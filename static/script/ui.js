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