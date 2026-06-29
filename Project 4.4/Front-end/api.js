async function loadItems(){

    const res = await fetch(API_URL,{
        headers:{
            Authorization:`Bearer ${getToken()}`
        }
    });

    return await res.json();

}


async function addItem(name){

    await fetch(API_URL,{

        method:"POST",

        headers:{
            Authorization:`Bearer ${getToken()}`,
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            name:name
        })

    });

}


async function deleteItem(id){

    await fetch(`${API_URL}?id=${id}`,{

        method:"DELETE",

        headers:{
            Authorization:`Bearer ${getToken()}`
        }

    });

}