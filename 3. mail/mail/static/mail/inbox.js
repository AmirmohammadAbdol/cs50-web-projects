document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('.nav-button').forEach(button => {
    button.addEventListener('click', () => {
        document.querySelectorAll('.nav-button').forEach(btn => {
            btn.classList.remove('btn-primary');
            btn.classList.add('btn-outline-primary');
        });
        
        button.classList.remove('btn-outline-primary');
        button.classList.add('btn-primary');
        }) 
    })
    

    // Use buttons to toggle between views
    document.querySelector('#inbox').addEventListener('click', () => load_mailbox('inbox'));
    document.querySelector('#sent').addEventListener('click', () => load_mailbox('sent'));
    document.querySelector('#archived').addEventListener('click', () => load_mailbox('archive'));
    document.querySelector('#compose').addEventListener('click', compose_email);

    document.querySelector('#compose-form').addEventListener('submit', send_email);

    // By default, load the inbox
    load_mailbox('inbox');
});

function compose_email() {

    // Show compose view and hide other views
    document.querySelector('#emails-view').style.display = 'none';
    document.querySelector('#compose-view').style.display = 'block';
    document.querySelector('#email-detail-view').style.display = 'none';

    // Clear out composition fields
    document.querySelector('#compose-recipients').value = '';
    document.querySelector('#compose-subject').value = '';
    document.querySelector('#compose-body').value = '';

    document.querySelector('#inbox').classList.remove('btn-primary');
    document.querySelector('#inbox').classList.add('btn-outline-primary');
    document.querySelector('#compose').classList.remove('btn-outline-primary');
    document.querySelector('#compose').classList.add('btn-primary');
}

function load_mailbox(mailbox) {

    document.querySelectorAll('.nav-button').forEach(button => {
        button.classList.remove('btn-primary');
        button.classList.add('btn-outline-primary');
    });
    const activeButton = document.querySelector(`#${mailbox}`);
    if (activeButton) {
        activeButton.classList.remove('btn-outline-primary');
        activeButton.classList.add('btn-primary');
    }

    // Show the mailbox and hide other views
    document.querySelector('#emails-view').style.display = 'block';
    document.querySelector('#compose-view').style.display = 'none';
    document.querySelector('#email-detail-view').style.display = 'none';

    // Show the mailbox name
    document.querySelector('#emails-view').innerHTML = `<h3>${mailbox.charAt(0).toUpperCase() + mailbox.slice(1)}</h3>`;

    fetch(`/emails/${mailbox}`)
    .then(response => response.json())
    .then(emails => {   
        emails.forEach(email => {
            const emailDiv = document.createElement('div');
            emailDiv.className = `email-item border rounded p-3 mb-2 ${email.read ? 'bg-light' : 'bg-white'}`;
            let headerLine = '';
            if (mailbox === 'sent') {
                headerLine = `
                    <div class="d-flex justify-content-between">
                        <span>To: <strong>${email.recipients.join(', ')}</strong></span>
                        <span class="text-muted">${email.timestamp}</span>
                    </div>
                `;
            } else {
                headerLine = `
                    <div class="d-flex justify-content-between">
                        <span>From: <strong>${email.sender}</strong></span>
                        <span class="text-muted">${email.timestamp}</span>
                    </div>
                `;
            }
            emailDiv.innerHTML = `
                ${headerLine}
                <div><span>Subject: <strong>${email.subject}</strong></span></div>
            `;
            emailDiv.addEventListener('click', function(){
                load_mail(email.id);
            })
            document.querySelector('#emails-view').append(emailDiv);
        })
    });
}

function send_email(event){
    event.preventDefault();
    const recipients = document.querySelector('#compose-recipients').value;
    const subject = document.querySelector('#compose-subject').value;
    const body = document.querySelector('#compose-body').value;

    fetch('/emails', {
        method: 'POST',
        body: JSON.stringify({
            recipients: recipients,
            subject:  subject,
            body: body
        })
        })
        .then(response => response.json())
        .then(result => {
            // Print result
            console.log(result);
            load_mailbox('sent');
        });
}

function load_mail(email_id){
    document.querySelector('#emails-view').style.display = 'none';
    document.querySelector('#compose-view').style.display = 'none';
    document.querySelector('#email-detail-view').style.display = 'block';

    fetch(`/emails/${email_id}`)
    .then(response => response.json())
    .then(email => {
        if (!email.read) {
            fetch(`/emails/${email_id}`, {
                method: 'PUT',
                body: JSON.stringify({read: true})
            });
        }

        let archiveButton = '';
        if (email.sender !== userEmail) {
            archiveButton = `
                <button class="btn btn-outline-secondary mt-2" id="archive-btn">
                    ${email.archived ? 'Unarchive' : 'Archive'}
                </button>
            `;
        }
            document.querySelector('#email-detail-view').innerHTML = `
            <div class="p-3 border rounded">
                <p><strong>From:</strong> ${email.sender}</p>
                <p><strong>To:</strong> ${email.recipients.join(', ')}</p>
                <p><strong>Subject:</strong> ${email.subject}</p>
                <p><strong>Timestamp:</strong> ${email.timestamp}</p>
                <hr>
                <p>${email.body.replace(/\n/g, '<br>')}</p>
                <div class="d-flex justify-content-between mt-3">
                    ${archiveButton}
                    <button class="btn btn-outline-primary mt-3" id="reply-btn">Reply</button>
                </div>
            </div>
        `;
        const archiveBtn = document.querySelector('#archive-btn');
        if (archiveBtn) {
            archiveBtn.addEventListener('click', () => {
                fetch(`/emails/${email_id}`, {
                    method: 'PUT',
                    body: JSON.stringify({ archived: !email.archived })
                })
                .then( () => { load_mailbox('inbox');
                    document.querySelector('#inbox').classList.remove('btn-outline-primary');
                    document.querySelector('#inbox').classList.add('btn-primary');
                    document.querySelector('#archived').classList.remove('btn-primary');
                    document.querySelector('#archived').classList.add('btn-outline-primary');
                });
            });
        }

        const replyBtn = document.querySelector('#reply-btn');
        if (replyBtn) {
            document.querySelector('#reply-btn').addEventListener('click', () => {
            compose_email();  
            document.querySelector('#compose-recipients').value = email.sender;
            
            let subject = email.subject.startsWith("Re:") ? email.subject : `Re: ${email.subject}`;
            document.querySelector('#compose-subject').value = subject;
            let quoted_body = `On ${email.timestamp}, ${email.sender} wrote: ${email.body}\n******\n`;
            console.log(`${quoted_body}`)
            document.querySelector('#compose-body').value = quoted_body;
        });
    }
    });
    
}