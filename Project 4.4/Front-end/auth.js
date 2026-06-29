function login() {

    window.location.href =
        `https://${DOMAIN}/login` +
        `?client_id=${CLIENT_ID}` +
        `&response_type=token` +
        `&scope=email+openid` +
        `&redirect_uri=${encodeURIComponent(REDIRECT_URI)}`;

}

function logout(){

    localStorage.removeItem("token");

    window.location.href =
        `https://${DOMAIN}/logout` +
        `?client_id=${CLIENT_ID}` +
        `&logout_uri=${encodeURIComponent(REDIRECT_URI)}`;

}

function saveToken() {

    if (!window.location.hash) return;

    const hash = window.location.hash.substring(1);

    const params = new URLSearchParams(hash);

    const token = params.get("access_token");

    if (token) {

        localStorage.setItem("token", token);

        history.replaceState({}, "", REDIRECT_URI);

    }

}

function getToken(){

    return localStorage.getItem("token");

}