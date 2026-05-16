// Express + React examples of XSS vulnerabilities

// Server-side: rendering user input as raw HTML
app.get("/profile", (req, res) => {
    const username = req.query.name;
    res.send(`<h1>Welcome, ${username}!</h1>`);
});

// React: dangerouslySetInnerHTML with user-controlled content
function Comment({ text }) {
    return <div dangerouslySetInnerHTML={{ __html: text }} />;
}

// jQuery: writing user input directly into the DOM
function showMessage(userInput) {
    $("#message").html(userInput);
    document.getElementById("output").innerHTML = userInput;
}
