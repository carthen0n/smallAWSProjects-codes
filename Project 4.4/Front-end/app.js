saveToken();

const loginBtn = document.getElementById("loginBtn");

const app = document.getElementById("app");

if(getToken()){

    loginBtn.style.display = "none";

    app.style.display = "block";

    refresh();

}else{

    loginBtn.onclick = login;

}

async function refresh(){

    const items = await loadItems();

    const container = document.getElementById("items");

    container.innerHTML = "";

    items.forEach(item=>{

        container.innerHTML += `
            <div class="item">

                ${item.name}

                <button onclick="remove('${item.id}')">

                    Delete

                </button>

            </div>
        `;

    });

}

async function create(){

    const input = document.getElementById("name");

    await addItem(input.value);

    input.value="";

    refresh();

}

async function remove(id){

    await deleteItem(id);

    refresh();

}

document.getElementById("addBtn").onclick = create;