/**
 * Opens the message form.
 */
function openMessage(){
    const cover = document.querySelector('#message_cover');
    const msg = document.querySelector('#message');
    document.querySelector('#message_error').style.visibility = 'hidden';
    document.querySelector('#message_sent').style.display = 'none';
    document.querySelector('#message_sending').style.display = 'none';
    cover.style.display = 'block';
    cover.style.opacity = 0.5;
    msg.style.display = 'block';
    msg.style.opacity = 1;
}

/**
 * Closes the message form.
 */
function closeMessage(){
    const cover = document.querySelector('#message_cover');
    const msg = document.querySelector('#message');
    cover.style.display = 'none';
    cover.style.opacity = 0;
    msg.style.display = 'none';
    msg.style.opacity = 0;
}

/**
 * Sets a language cookie and reloads the page.
 *
 * @param {String} lang Two letter language code.
 * @todo Make this only accept languages accepted by django.
 */
function setLanguage(lang){
    document.cookie = "language=" + lang + ";path=/;max-age=31536000";
    location.reload();
}

/**
 * Disables the ability to close the message from.
 *
 * It hiddes the cross icon in the title bar, and clicking the title will do
 * nothing.
 */
function disableCloseMessage(){
    document.querySelector('#message_close').style.opacity = 0;
    const title = document.querySelector('#message_title');
    title.onclick = null;
    title.style.cursor = 'initial';
}

/**
 * Enables the ability to close the message from.
 *
 * It shows the cross icon in the title bar, and clicking the title will close
 * the form.
 */
function enableCloseMessage(){
    document.querySelector('#message_close').style.opacity = 1;
    const title = document.querySelector('#message_title');
    title.onclick = function(){closeMessage();};
    title.style.cursor = 'pointer';
}

/**
 * Sends the message.
 *
 * If the message is propperly sent, a confirmation will appear. If there was
 * an error, a label will be displayed.
 */
function sendMessage(){
    const form = document.querySelector('#message_form');
    const fd = new FormData(form);
    const name = fd.get('name') ?? '';
    const email = fd.get('email') ?? '';
    const text = fd.get('message') ?? '';
    const lang = fd.get('lang') ?? '';
    // TODO: Validate and return if not valid
    disableCloseMessage();
    document.querySelector('#message_error').style.visibility = 'hidden';
    document.querySelector('#message_sending').style.display = 'flex';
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
    .then(response => {
        if (!response.ok) {throw new Error(response.text)}
        document.querySelector('#message_sending').style.display = 'none';
        document.querySelector('#message_sent').style.display = 'flex';
        form.reset();
        return response.json
    })
    .catch(error => {
        document.querySelector('#message_error').style.visibility = 'visible';
        console.log("Error sending message:" + error);
    })
    .finally(() => {
        document.querySelector('#message_sending').style.display = 'none';
        enableCloseMessage();
    });
}