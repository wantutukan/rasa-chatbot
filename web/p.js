const chatBox = document.getElementById("chat-box");
const input = document.getElementById("message");

/* =========================
   TIME
========================= */

function getTime(){

    const now = new Date();

    return now.toLocaleTimeString([],{
        hour:"2-digit",
        minute:"2-digit"
    });

}

/* =========================
   USER MESSAGE
========================= */

function addUserMessage(text){

    const msg = document.createElement("div");

    msg.classList.add("message","user-message");

    msg.innerHTML = `
        ${text}
        <div class="timestamp">${getTime()}</div>
    `;

    chatBox.appendChild(msg);

    scrollBottom();

}

/* =========================
   BOT MESSAGE
========================= */

function addBotMessageTyping(text){

    const wrapper = document.createElement("div");

    wrapper.classList.add("bot-wrapper");

    wrapper.innerHTML = `

        <img src="bot.png" class="bot-avatar">

        <div class="message bot-message"></div>

    `;

    chatBox.appendChild(wrapper);

    const msg = wrapper.querySelector(".bot-message");

    let i = 0;

    function typing(){

        if(i < text.length){

            msg.innerHTML =
                text.substring(0,i+1).replace(/\n/g,"<br>") +
                `<div class="timestamp">${getTime()}</div>`;

            i++;

            scrollBottom();

            setTimeout(typing,12);

        }

    }

    typing();

}
/* =========================
   TYPING INDICATOR
========================= */

function showTyping(){

    const typing = document.createElement("div");

    typing.classList.add("message","bot-message","typing");

    typing.id = "typing";

    typing.textContent = "Bot sedang mengetik...";

    chatBox.appendChild(typing);

    scrollBottom();

}

function removeTyping(){

    const typing = document.getElementById("typing");

    if(typing){
        typing.remove();
    }

}

/* =========================
   AUTO SCROLL
========================= */

function scrollBottom(){

    chatBox.scrollTop = chatBox.scrollHeight;

}

/* =========================
   SEND MESSAGE
========================= */

function sendMessage(){

    const message = input.value.trim();

    if(message === "") return;

    addUserMessage(message);

    input.value = "";

    showTyping();

    fetch("http://localhost:5005/webhooks/rest/webhook",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            sender:"user",
            message:message
        })

    })

    .then(res=>res.json())

    .then(data=>{

        removeTyping();

        if(data.length > 0){

            data.forEach(response => {

                if(response.text){

                    addBotMessageTyping(response.text);

                }

            });

        }else{

            addBotMessageTyping(
                "Maaf, saya tidak menemukan jawaban."
            );

        }

    })

    .catch(error=>{

        removeTyping();

        addBotMessageTyping(
            "Maaf terjadi kesalahan koneksi."
        );

        console.error(error);

    });

}

/* =========================
   ENTER KEY
========================= */

input.addEventListener("keypress",function(e){

    if(e.key === "Enter"){

        sendMessage();

    }

});

/* =========================
   GREETING AWAL
========================= */

window.onload = function(){

    addBotMessageTyping(
`Halo 👋

Saya IntanscBot.

Saya siap membantu:
• Aktivitas
• Konsultasi
• Panduan Sistem
• Informasi Fitur E-Learning`
    );

}
