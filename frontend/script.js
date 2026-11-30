async function askQuestion(){

    const question=document.getElementById("question").value.trim();

    if(question==="") return;

    const chat=document.getElementById("chat");

    chat.innerHTML+=`

    <div class="user">

        <div class="bubble">

            ${question}

        </div>

    </div>

    `;

    document.getElementById("question").value="";

    chat.innerHTML+=`

    <div class="bot" id="loading">

        <div class="bubble">

            🤖 Thinking...

        </div>

    </div>

    `;

    chat.scrollTop=chat.scrollHeight;

    try{

        const response=await fetch("http://127.0.0.1:8000/ask",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({

                question:question

            })

        });

        const data=await response.json();

        document.getElementById("loading").remove();

        let answer=data.answer;

        answer=answer.replace(/Q:.*?A:/is,"");

        answer=answer.replace(/^A:/i,"");

        answer=answer.trim();

        chat.innerHTML+=`

        <div class="bot">

            <div class="bubble">

                ${answer}

            </div>

        </div>

        `;

    }

    catch{

        document.getElementById("loading").remove();

        chat.innerHTML+=`

        <div class="bot">

            <div class="bubble">

                Unable to connect to the server.

            </div>

        </div>

        `;

    }

    chat.scrollTop=chat.scrollHeight;

}

function clearChat(){

    document.getElementById("chat").innerHTML=`

    <div class="bot">

        <div class="bubble">

        Hello 👋<br><br>

        Ask me anything about our products.

        </div>

    </div>

    `;

}