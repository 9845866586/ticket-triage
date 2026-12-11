async function triageTicket() {
    const ticket = document.getElementById("ticket").value;

    if (!ticket.trim()) {
        alert("Please enter a ticket!");
        return;
    }

    const response = await fetch("/triage", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "ticket=" + encodeURIComponent(ticket)
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `
        <h2>Ticket Result</h2>
        <p>Category: ${data.category}</p>
        <p>Priority: ${data.priority}</p>
        <p>Sentiment: ${data.sentiment}</p>
        <p>Team: ${data.team}</p>
        <p>Reply: ${data.reply}</p>
    `;
}