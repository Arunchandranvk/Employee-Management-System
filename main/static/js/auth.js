let users = JSON.parse(localStorage.getItem("users")) || [];

function register() {
  const username = regUsername.value;
  const email = regEmail.value;
  const password = regPassword.value;

  if (!username || !email || !password) {
    alert("All fields required");
    return;
  }

  if (users.find(u => u.username === username)) {
    alert("User already exists");
    return;
  }

  users.push({ username, email, password });
  localStorage.setItem("users", JSON.stringify(users));
  alert("Registered successfully");
  window.location.href = "/login/";
}

function login() {
  const username = loginUsername.value;
  const password = loginPassword.value;

  const user = users.find(
    u => u.username === username && u.password === password
  );

  if (!user) {
    alert("Invalid credentials");
    return;
  }

  localStorage.setItem("loggedUser", username);
  window.location.href = "/dashboard/";
}

function logout() {
  localStorage.removeItem("loggedUser");
  window.location.href = "/login/";
}

/* Route Guard */
if (
  !localStorage.getItem("loggedUser") &&
  !location.pathname.includes("login") &&
  !location.pathname.includes("register")
) {
  location.href = "/login/";
}
