from flask import Flask, render_template, url_for, request,redirect,flash,session,send_from_directory
from flask_mail import Mail, Message
import mysql.connector
import os
from werkzeug.utils import secure_filename
from flask import send_from_directory
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.events import EVENT_JOB_EXECUTED, EVENT_JOB_ERROR
from datetime import datetime,date
import pytesseract
from PIL import Image
from docx import Document
import fitz 
from flask import send_file
from reportlab.lib.pagesizes import A4
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.utils import simpleSplit
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, Frame, Image,SimpleDocTemplate,PageBreak,Spacer
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
import io




UPLOAD_FOLDER = 'static/uploads'  # or your full path
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS



app=Flask(__name__)
app.secret_key = 'your_secret_key_here'
app.secret_key = 'supersecretkey'  # This enables flashing!

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'sahanatoufiq2311@gmail.com'       #Gmail
app.config['MAIL_PASSWORD'] = 'gooz pevh'     #App Password from Google

mail = Mail(app)


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"






scheduler = BackgroundScheduler()
scheduler.start()

@app.route('/set_winner/<int:tender_id>/<int:vendor_id>', methods=['POST'])
def set_winner(tender_id, vendor_id):
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    # 1. Set this vendor as the winner in tenders table
    cursor.execute("UPDATE tenders SET bid_winner_id = %s WHERE id = %s", (vendor_id, tender_id))

    # 2. Update this bid as Accepted in bids
    cursor.execute("UPDATE bids SET admin_decision = 'Accepted' WHERE tender_id = %s AND vendor_id = %s", (tender_id, vendor_id))

    # 3. Mark all other bids for same tender as Rejected
    cursor.execute("UPDATE bids SET admin_decision = 'Rejected' WHERE tender_id = %s AND vendor_id != %s", (tender_id, vendor_id))

    mydb.commit()
    cursor.close()
    mydb.close()

    flash('Tender Allotted Successfully!', 'success')
    return redirect(url_for('adminbids'))


@app.route('/reject_bid/<int:tender_id>/<int:vendor_id>', methods=['POST'])
def reject_bid(tender_id, vendor_id):
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    cursor.execute("UPDATE bids SET admin_decision = 'Rejected' WHERE tender_id = %s AND vendor_id = %s", (tender_id, vendor_id))

    mydb.commit()
    cursor.close()
    mydb.close()

    flash('Bid marked as Rejected.', 'info')
    return redirect(url_for('adminbids'))


@app.route('/pending_bid/<int:tender_id>/<int:vendor_id>', methods=['POST'])
def pending_bid(tender_id, vendor_id):
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    cursor.execute("UPDATE bids SET admin_decision = 'Pending' WHERE tender_id = %s AND vendor_id = %s", (tender_id, vendor_id))

    mydb.commit()
    cursor.close()
    mydb.close()

    flash('Bid status set to Pending.', 'warning')
    return redirect(url_for('adminbids'))







@app.route('/index')
def index():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for('login'))

    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    # Check if there are new notifications (unanswered questions answered by admin)
    cursor.execute("""
        SELECT COUNT(*) FROM tender_qa
        WHERE user_id = %s AND answer IS NOT NULL AND status = 'answered' AND is_notified = FALSE
    """, (user_id,))
    new_notifications = cursor.fetchone()[0]

    show_toast = new_notifications > 0  # Should show the toast notification if true
    mydb.close()

    return render_template('index.html', show_toast=show_toast)






@app.route('/aboutus')
def about():
	return render_template('aboutus.html')





@app.route('/details')
def details():
    tender_id = request.args.get('id')
    if not tender_id:
        return "Tender ID missing", 400

    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
    tender = cursor.fetchone()

    if not tender:
        mydb.close()
        return "Tender not found", 404

    end_date = tender[3]  # Already a date object
    status = tender[5]

    today = date.today()
    print(f"Today: {today}, End Date: {end_date}")

    if end_date < today and status.lower() == "open":
        print("Tender expired. Updating status to closed.")
        cursor.execute("UPDATE tenders SET status = %s WHERE id = %s", ("closed", tender_id))
        mydb.commit()

        # Convert to list to update for frontend display
        tender = list(tender)
        tender[5] = "closed"

    mydb.close()
    return render_template("details.html", col=[tender], user_id=session.get("user_id"))



@app.route('/ask_question', methods=['POST'])
def ask_question():
    tender_id = request.form['tender_id']
    user_id = request.form['user_id']
    question = request.form['question']
    
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    query = """
        INSERT INTO tender_qa (tender_id, user_id, question, status, created_at)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (tender_id, user_id, question, 'pending', datetime.now()))

    mydb.commit()
    cursor.close()
    mydb.close()
    flash("Your question has been submitted successfully!", "success")

    return redirect(url_for('details', id=tender_id))






@app.route('/logout')
def logout():
    # Clear the session data to log the user out
    session.clear()
    return redirect(url_for('login'))  






@app.route('/login', methods=['GET', 'POST'])
def login():
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    if request.method == 'POST':
        email = request.form.get('username').strip()
        password = request.form.get('password').strip()

        if not email or not password:
            flash("Both email and password are required!", "error")
            return render_template('login.html')

        # Debug print
        print(f"Trying to log in with email: {email} and password: {password}")

        cursor.execute("SELECT user_id, name, password, role , email FROM user WHERE email = %s", (email,))
        data = cursor.fetchone()

        print(f"Data from DB: {data}")  # Show what came from DB

        if data:
            db_password = data[2].strip()  # Remove extra spaces
            if password == db_password:
                session['user_id'] = data[0]
                session['username'] = data[1]
                session['role'] = data[3]
                session['user_email'] = data[4] 

                # Check for new notifications for the user (answered questions)
                cursor.execute("""
                    SELECT COUNT(*) 
                    FROM tender_qa qa
                    WHERE qa.user_id = %s AND qa.answer IS NOT NULL AND qa.status = 'pending'
                """, (data[0],))

                # Fetch the count of new notifications
                new_notifications = cursor.fetchone()[0]

                # If there are new notifications, set a session flag
                if new_notifications > 0:
                    session['new_notifications'] = True
                else:
                    session['new_notifications'] = False

                # No need to call fetchall() here, it's not needed

                if data[3] == 'superadmin':
                    return redirect(url_for('adminindex'))
                else:
                    return redirect(url_for('index'))
            else:
                flash("Incorrect password", "error")
        else:
            flash("Email not found", "error")

        return render_template('login.html')

    return render_template('login.html')












app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')  # Make sure 'static/uploads' folder exists
@app.route('/bidding', methods=['GET', 'POST'])
def bids():
    if request.method == 'POST':
        tender_id = request.form.get('tender_id')
        amount = request.form.get('amount')
        time_required = request.form.get('timeline')
        preference = request.form.get('Preference')
        engineering = request.form.get('engineering')

        uploaded_file = request.files.get('uploadfile')
        filename = None
        if uploaded_file and uploaded_file.filename != '':
            filename = secure_filename(uploaded_file.filename)
            upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            uploaded_file.save(upload_path)

        user_id = session.get('user_id')
        user_email = session.get('user_email')

        if user_id is None:
            flash("You need to log in to place a bid.", "error")
            return redirect(url_for('login'))

        mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
        cursor = mydb.cursor()

        # Check existing bid
        cursor.execute("SELECT * FROM bids WHERE tender_id = %s AND vendor_id = %s", (tender_id, user_id))
        if cursor.fetchone():
            flash("You already bid on this tender.", "error")
            cursor.close()
            mydb.close()
            return redirect(url_for('bids', id=tender_id))

        cursor.execute("SELECT title FROM tenders WHERE id = %s", (tender_id,))
        result = cursor.fetchone()
        tender_title = result[0] if result else "Unknown Tender"

        # Insert bid
        cursor.execute("INSERT INTO bids (tender_id, bid_amount, time_required, vendor_id, uploaded_doc, preference, Engineering) VALUES (%s, %s, %s, %s, %s, %s, %s)", 
                       (tender_id, amount, time_required, user_id, filename, preference, engineering))
        mydb.commit()

        # Generate polished PDF in memory
        pdf_buffer = io.BytesIO()
        c = canvas.Canvas(pdf_buffer, pagesize=letter)
        width, height = letter

        # Draw logo (adjust path to your logo)
        base_dir = os.path.abspath(os.path.dirname(__file__))
        logo_path = os.path.join(base_dir, "static", "logo1.png")
        if os.path.exists(logo_path):
            c.drawImage(logo_path, 50, height - 100, width=80, height=80, preserveAspectRatio=True, mask='auto')

        # Title
        c.setFont("Helvetica-Bold", 20)
        c.setFillColor(colors.HexColor("#0a3d62"))
        c.drawString(150, height - 70, "Bid Confirmation")

        # Horizontal line
        c.setStrokeColor(colors.HexColor("#0a3d62"))
        c.setLineWidth(2)
        c.line(50, height - 110, width - 50, height - 110)

        # Bid details labels and values
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, height - 140, "Tender Title:")
        c.drawString(50, height - 160, "Tender ID:")
        c.drawString(50, height - 180, "Bid Amount:")
        c.drawString(50, height - 200, "Time Required:")
        c.drawString(50, height - 220, "Preference:")
        c.drawString(50, height - 240, "Engineering:")
        c.drawString(50, height - 260, "Bidder ID:")

        c.setFont("Helvetica", 14)
        c.drawString(200, height - 140, tender_title)
        c.drawString(200, height - 160, str(tender_id))
        c.drawString(200, height - 180, str(amount))
        c.drawString(200, height - 200, str(time_required))
        c.drawString(200, height - 220, preference)
        c.drawString(200, height - 240, engineering)
        c.drawString(200, height - 260, str(user_id))

        # Footer message
        c.setFont("Helvetica-Oblique", 10)
        c.setFillColor(colors.gray)
        c.drawCentredString(width / 2, 30, "Thank you for bidding with TenderSphere. For support contact info@tenderspheresupportcom")

        c.save()
        pdf_buffer.seek(0)

        # Send email with attachment
        msg = Message("Your Bid Confirmation", sender=app.config['MAIL_USERNAME'], recipients=[user_email])
        msg.body = f"Hello,\n\nYour bid for '{tender_title}' has been received successfully.\n\nRegards,\nTender Sphere Team"
        msg.attach("bid_confirmation.pdf", "application/pdf", pdf_buffer.read())
        mail.send(msg)

        cursor.close()
        mydb.close()

        flash("Bid submitted and confirmation email sent.", "success")
        return redirect(url_for('bids', id=tender_id))

    else:
        tender_id = request.args.get('id')
        mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
        cursor = mydb.cursor()
        cursor.execute("SELECT title FROM tenders WHERE id = %s", (tender_id,))
        result = cursor.fetchone()
        tender_title = result[0] if result else "Unknown Tender"
        cursor.close()
        mydb.close()
        return render_template('bidding.html', tender_id=tender_id, tender_title=tender_title)










# Route to serve uploaded files (for admin to download)
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)









@app.route('/notifications')
def notifications():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for('login'))

    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    # Tender Q&A Notifications
    cursor.execute("""
        SELECT qa.id, t.title, qa.question, qa.answer, qa.status, qa.created_at
        FROM tender_qa qa
        JOIN tenders t ON qa.tender_id = t.id
        WHERE qa.user_id = %s
        ORDER BY qa.created_at DESC
    """, (user_id,))
    notifications_data = cursor.fetchall()

    # Check unanswered new answers for toast
    cursor.execute("""
        SELECT COUNT(*) FROM tender_qa 
        WHERE user_id = %s AND answer IS NOT NULL AND is_notified = FALSE
    """, (user_id,))
    qna_new_count = cursor.fetchone()[0]
    session['new_qna'] = qna_new_count > 0

    cursor.execute("""
        UPDATE tender_qa SET is_notified = TRUE 
        WHERE user_id = %s AND answer IS NOT NULL AND is_notified = FALSE
    """, (user_id,))
    mydb.commit()

    # Admin Notifications (bid accepted/rejected/etc)
    cursor.execute("""
    SELECT an.message, an.created_at, t.title, b.admin_decision
    FROM admin_notifications an
    JOIN bids b ON an.bid_id = b.id
    JOIN tenders t ON b.tender_id = t.id
    WHERE an.user_id = %s
    ORDER BY an.created_at DESC
    """, (user_id,))
    admin_notifications = cursor.fetchall()

    # For unread toast alerts
    cursor.execute("""
        SELECT message FROM admin_notifications 
        WHERE user_id = %s AND is_read = 0
    """, (user_id,))
    unread_admin_msgs = [row[0] for row in cursor.fetchall()]
    session['admin_toast'] = unread_admin_msgs

    cursor.execute("""
        UPDATE admin_notifications 
        SET is_read = 1
        WHERE user_id = %s AND is_read = 0
    """, (user_id,))
    mydb.commit()

    cursor.close()
    mydb.close()

    return render_template('notifications.html',
                           notifications=notifications_data,
                           admin_notifications=admin_notifications)








@app.route('/search')
def search():
	return render_template('search.html')






@app.route('/signup', methods=['GET', 'POST'])
def signup():
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()
    
    if request.method == 'POST':
        userName = request.form.get('username')
        companyname = request.form.get('company')
        email = request.form.get('email')
        number = request.form.get('number')
        password = request.form.get('password')
        address = request.form.get('address')

        if not email:
            msg = "Email is required"
            return render_template('signup.html', message=msg)
        
        if not userName or not email or not number or not password:
            msg = "All fields are required"
            return render_template('signup.html', message=msg)

        # Check if any superadmin already exists
        cursor.execute("SELECT COUNT(*) FROM user WHERE role = 'superadmin'")
        superadmin_exists = cursor.fetchone()[0]

        # If no superadmin exists, assign the first superadmin role
        role = 'user'  # Default role
        if superadmin_exists == 0 and email == 'superadmin@gmail.com':  # Change this to your desired email
            role = 'superadmin'

        # Insert user into the database
        sql = "INSERT INTO user(name, company, email, contact_number, password, address, role) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        val = (userName, companyname, email, number, password, address, role)
        cursor.execute(sql, val)
        mydb.commit()

        cursor.close()
        mydb.close()

        msg = "Sign up successful!"
        return render_template('login.html', message=msg)
    
    return render_template('signup.html')






UPLOAD_FOLDER ='C:\\Users\\sahana toufiq\\Downloads'
@app.route('/mybids')
def mybids():
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    user_id = session.get('user_id')
    if not user_id:
        flash("You need to log in to view your bids.", "error")
        return redirect(url_for('login'))

    sql = """
    SELECT 
        t.title AS tender_title, 
        b.bid_amount AS bid_amount, 
        b.submission_date AS bid_date,
        b.uploaded_doc AS bid_uploaded_doc,
        t.status AS tender_status,
        t.bid_winner_id AS bid_winner_id,
        (SELECT MIN(bid_amount) FROM bids WHERE tender_id = t.id) AS min_bid_amount
    FROM 
        bids b
    JOIN 
        tenders t ON b.tender_id = t.id
    WHERE 
        b.vendor_id = %s
    """

    cursor.execute(sql, (user_id,))
    bids = cursor.fetchall()

    cursor.close()
    mydb.close()

    return render_template('mybids.html', bids=bids)






# Route to serve uploaded files







@app.route('/userprofile', methods=['GET', 'POST'])
def userprofile():
    # Ensure the user is logged in (check for session)
    if 'user_id' not in session:
        flash("You need to be logged in to access this page.", "error")
        return redirect(url_for('login'))

    # Connect to the database
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    if request.method == 'POST':
        # Get the updated username and email from the form
        new_username = request.form.get('username')
        new_email = request.form.get('email')

        # Get the current user ID from the session
        user_id = session['user_id']

        # Update the user info in the database
        sql = """
        UPDATE user
        SET name = %s, email = %s
        WHERE user_id = %s
        """
        val = (new_username, new_email, user_id)

        cursor.execute(sql, val)
        mydb.commit()  # Commit the changes to the database

        # Update the session with the new username and email (for immediate reflection on profile)
        session['username'] = new_username
        session['email'] = new_email

        flash("Profile updated successfully!", "success")
        return redirect(url_for('index'))  # Redirect back to the profile page to show changes

    else:
        # On GET request, render the profile page with the current user info from the session
        return render_template('userprofile.html')





@app.route('/dashboard')
def dashboard():
	return render_template('dashboard.html')



@app.route('/active-tenders')
def active_tenders():
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    # Step 1: Open tenders first, ordered by most recently added (id DESC)
    cursor.execute("""
        SELECT * FROM tenders
        WHERE status = 'open'
        ORDER BY id DESC
    """)
    open_tenders = cursor.fetchall()

    # Step 2: Closed tenders next, ordered by id DESC (optional)
    cursor.execute("""
        SELECT * FROM tenders
        WHERE status = 'closed'
        ORDER BY id DESC
    """)
    closed_tenders = cursor.fetchall()

    mydb.close()

    # Combine both lists: open first, then closed
    val = open_tenders + closed_tenders

    return render_template("active-tenders.html", val=val)






@app.route('/contactus')
def contact():
        return render_template('contactus.html')





@app.route('/adminindex')
def adminindex():
        return render_template('adminindex.html')	




@app.route('/adminadd_tenders')
def adminadd_tenders():
    message = request.args.get('message')  # Get the success message from redirect
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()
    sql = "SELECT * FROM tenders"
    cursor.execute(sql)
    alldata = cursor.fetchall()
    cursor.close()
    mydb.close()
    return render_template('adminadd_tenders.html', val=alldata, message=message)





@app.route('/delete')
def remove():
	mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
	cursor = mydb.cursor()
	id=request.args.get('id')
	sql = "delete from tenders where id=%s"
	v=(id,)
	cursor.execute(sql,v)  
	return redirect(url_for('adminadd_tenders'))





@app.route('/edit_tender/<int:id>', methods=['GET', 'POST'],endpoint='edit_tender')
def edit_tender(id):
    tender = None
    message = None
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    if request.method == 'POST':
        # Get form data
        title = request.form.get('title')
        description = request.form.get('description')
        enddate = request.form.get('enddate')
        amount = request.form.get('amount')
        Sqft = request.form.get('Sqft')
        location = request.form.get('location')
        deadline = request.form.get('deadline')
        qualification = request.form.get('qualification')
        additional_info = request.form.get('additional_info')
        bid_history = request.form.get('bid_history')
        long_description = request.form.get('long_description')

        # Handle image uploads (1 to 3)
        images = [request.files.get(f'image{i}') for i in range(1, 4)]
        image_filenames = []

        for img in images:
            if img and img.filename:
                image_filename = secure_filename(img.filename)
                image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
                img.save(image_path)
                image_filenames.append(image_filename)
            else:
                image_filenames.append(None)

        image_filenames = image_filenames[:3]

        # Detect if this is insert or update
        tender_id = request.form.get('id')

        if tender_id:  # UPDATE
            cursor.execute("SELECT image1, image2, image3 FROM tenders WHERE id = %s", (tender_id,))
            row = cursor.fetchone()
            image_filenames = [img if img is not None else existing for img, existing in zip(image_filenames, row)]

            sql = """
                UPDATE tenders SET 
                    title=%s, description=%s, end_date=%s, amount=%s, deadline=%s, 
                    image1=%s, image2=%s, image3=%s, sqft=%s, location=%s,
                    qualification=%s, additional_info=%s, bid_history=%s, long_description=%s
                WHERE id=%s
            """
            cursor.execute(sql, (
                title, description, enddate, amount, deadline,
                image_filenames[0], image_filenames[1], image_filenames[2],
                Sqft, location, qualification, additional_info, bid_history, long_description,
                tender_id
            ))
            mydb.commit()
            cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
            tender = cursor.fetchone()
            generate_tender_pdf(tender)
            message = "Tender updated successfully."
            return redirect(url_for('adminadd_tenders', message=message))

        else:  # INSERT
            try:
                sql = """
                    INSERT INTO tenders (
                        title, description, end_date, amount, deadline, 
                        image1, image2, image3, sqft, location,
                        qualification, additional_info, bid_history, long_description
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (
                    title, description, enddate, amount, deadline,
                    image_filenames[0], image_filenames[1], image_filenames[2],
                    Sqft, location, qualification, additional_info, bid_history, long_description
                ))
                mydb.commit()
                tender_id = cursor.lastrowid
                cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
                tender = cursor.fetchone()
                generate_tender_pdf(tender)
                message = "Tender added successfully."
                return redirect(url_for('adminadd_tenders', message=message))
            except Exception as e:
                print("Insert Error:", e)
                return f"Error inserting tender: {e}"

    # GET request - load form data for editing
    if id != 0:
        cursor.execute("SELECT * FROM tenders WHERE id = %s", (id,))
        tender = cursor.fetchone()

    cursor.close()
    mydb.close()
    return render_template('admindetail1.html', tender=tender, message=message)




def extract_text_from_file(file_path): 
    ext = os.path.splitext(file_path)[1].lower()

    try:
        if ext in ['.png', '.jpg', '.jpeg']:
            # Image files
            img = Image.open(file_path)
            return pytesseract.image_to_string(img)

        elif ext == '.pdf':
            # PDF files
            text = ""
            doc = fitz.open(file_path)
            for page in doc:
                text += page.get_text()
            return text

        elif ext == '.docx':
            # Word files
            doc = Document(file_path)
            text = '\n'.join([para.text for para in doc.paragraphs])
            return text

        else:
            return "Unsupported file type"

    except Exception as e:
        return f"Error reading file: {str(e)}"




def verify_document(extracted_text, doc_filename, bid_id):
    # Define keywords to check in the extracted text
    keywords = ['contract', 'agreement', 'terms', 'bid', 'document','PAN','Certificate']

    # Ensure case-insensitive matching
    extracted_text_lower = extracted_text.lower()
    found_keywords = [keyword for keyword in keywords if keyword in extracted_text_lower]

    # Avoid division by zero
    if not keywords:
        return False, [], 0.0

    # Calculate confidence score
    confidence_score = (len(found_keywords) / len(keywords)) * 100

    # Determine validity
    is_valid = confidence_score >= 50

    # Set verification values
    doc_status = "Valid" if is_valid else "Invalid"
    admin_decision = "Accepted" if is_valid else "Rejected"

    # Update the database
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="company"
    )
    cursor = mydb.cursor()

    sql = """
        UPDATE bids
        SET doc_status = %s,
            confidence_score = %s,
            admin_decision = %s
        WHERE id = %s
    """
    cursor.execute(sql, (doc_status, confidence_score,admin_decision, bid_id))
    mydb.commit()

    cursor.close()
    mydb.close()

    return is_valid, found_keywords, confidence_score





def generate_tender_pdf(tender):
    os.makedirs("static/pdfs", exist_ok=True)  # Ensure directory exists
    filename = f"tender_{tender[0]}.pdf"
    filepath = os.path.join("static", "pdfs", filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, f"Tender ID: {tender[0]}")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, f"Title: {tender[1]}")
    c.drawString(50, height - 100, f"Description: {tender[2]}")
    c.drawString(50, height - 120, f"End Date: {tender[3]}")
    c.drawString(50, height - 140, f"Amount: {tender[4]}")
    c.drawString(50, height - 160, f"Total Sqft: {tender[11]}")
    c.drawString(50, height - 180, f"Location: {tender[12]}")
    c.drawString(50, height - 210, "Qualification:")
    c.drawString(70, height - 230, tender[13][:100])
    c.drawString(50, height - 260, "Additional Info:")
    c.drawString(70, height - 280, tender[14][:100])
    c.drawString(50, height - 310, "Bid History:")
    c.drawString(70, height - 330, tender[15][:100])
    c.drawString(50, height - 360, "Long Description:")
    c.drawString(70, height - 380, tender[16][:100])
    c.save()
    return filepath

def generate_tender_pdf(tender):
    os.makedirs("static/pdfs", exist_ok=True)
    filename = f"tender_{tender[0]}.pdf"
    filepath = os.path.join("static", "pdfs", filename)

    # PDF Setup
    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    # Add logo
    logo_path = "static/logo1.png"  # ensure this file exists
    if os.path.exists(logo_path):
        c.drawImage(logo_path, 50, height - 100, width=80, preserveAspectRatio=True)

    # Website name
    c.setFont("Helvetica-Bold", 20)
    c.drawString(140, height - 70, "MyTenderPortal")

    # Heading
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(colors.HexColor("#102b3f"))
    c.drawString(50, height - 120, f"Tender ID: {tender[0]}")

    # Define style for justified text
    styles = getSampleStyleSheet()
    justified_style = ParagraphStyle(
        name='Justify',
        parent=styles['Normal'],
        fontName="Helvetica",
        fontSize=11,
        leading=16,
        alignment=TA_JUSTIFY,
        textColor=colors.black,
    )

    # Prepare content
    content = [
        f"<b>Title:</b> {tender[1]}",
        f"<b>Description:</b> {tender[2]}",
        f"<b>End Date:</b> {tender[3]}",
        f"<b>Amount:</b> {tender[4]}",
        f"<b>Total Sqft:</b> {tender[11]}",
        f"<b>Location:</b> {tender[12]}",
        f"<b>Qualification:</b> {tender[13]}",
        f"<b>Additional Info:</b> {tender[14]}",
        f"<b>Bid History:</b> {tender[15]}",
        f"<b>Long Description:</b> {tender[16]}",
    ]

    # Create paragraphs
    y_position = height - 150
    for para in content:
        p = Paragraph(para, justified_style)
        w, h = p.wrap(width - 100, height)
        if y_position - h < 50:
            c.showPage()
            y_position = height - 50
        p.drawOn(c, 50, y_position - h)
        y_position -= (h + 10)

    c.save()
    return filepath





@app.route('/adminbids')
def adminbids():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="company"
    )
    cursor = mydb.cursor(dictionary=True)

    # Join bids with user and tenders to get all necessary info
    sql = """
    SELECT 
        b.id AS bid_id,
        b.tender_id,
        b.vendor_id,
        b.bid_amount,
        b.submission_date,
        b.uploaded_doc,
        b.doc_status,
        b.confidence_score,
        b.admin_decision,
        u.name AS user_name,
        u.company AS company_name,
        t.title AS tender_title,
        t.end_date,
        t.bid_winner_id,
        w.name AS winner_name
    FROM bids b
    JOIN `user` u ON b.vendor_id = u.user_id
    JOIN tenders t ON b.tender_id = t.id
    LEFT JOIN `user` w ON t.bid_winner_id = w.user_id
    """

    cursor.execute(sql)
    bids = cursor.fetchall()

    combined_data = []
    current_time = datetime.now().date()  # Ensure it's a date object for comparison
    for bid in bids:
        # Extract text and verify document if uploaded
        if bid['uploaded_doc']:
            document_path = os.path.join(app.config['UPLOAD_FOLDER'], bid['uploaded_doc'])
            extracted_text = extract_text_from_file(document_path)
            is_valid, found_keywords, confidence_score_verified = verify_document(
                extracted_text,
                bid['bid_id'],
                bid['user_name']
            )
        else:
            is_valid, found_keywords, confidence_score_verified = None, None, None

        # Check if this bid is the winner
        is_winner = (
            bid.get('bid_winner_id') is not None and
            bid['vendor_id'] == bid['bid_winner_id']
        )

        combined_data.append({
            'bid_id': bid['bid_id'],
            'tender_id': bid['tender_id'],
            'vendor_id': bid['vendor_id'],
            'bid_amount': bid['bid_amount'],
            'bid_date': bid['submission_date'],
            'upload_doc': bid['uploaded_doc'],
            'doc_status': bid['doc_status'],
            'confidence_score': bid['confidence_score'],
            'admin_decision': bid['admin_decision'],
            'user_name': bid['user_name'],
            'company_name': bid['company_name'],
            'tender_title': bid['tender_title'],
            'winner_name': bid['winner_name'],
            'end_date': bid['end_date'],
            'is_valid': is_valid,
            'found_keywords': found_keywords,
            'confidence_score_verified': confidence_score_verified,
            'is_winner': is_winner,
            'current_time': current_time
        })

    cursor.close()
    mydb.close()

    return render_template('adminbids.html', combined_data=combined_data, current_time=current_time)










@app.route('/update_admin_decision/<int:bid_id>', methods=['POST'])
def update_admin_decision(bid_id):
    admin_decision = request.form['bid_status']
    decision_message = request.form.get('decision_message', '').strip()

    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    cursor.execute("SELECT vendor_id FROM bids WHERE id = %s", (bid_id,))
    result = cursor.fetchone()

    if result:
        vendor_id = result[0]

        cursor.execute("""
            UPDATE bids
            SET admin_decision = %s
            WHERE id = %s
        """, (admin_decision, bid_id))

        if not decision_message:
            if admin_decision == 'Rejected':
                decision_message = "Your bid has been rejected."
            elif admin_decision == 'Accepted':
                decision_message = "Your bid has been accepted."
            else:
                decision_message = f"Bid status updated to {admin_decision}."

        cursor.execute("""
            INSERT INTO admin_notifications (bid_id, user_id, message, created_at, is_read)
            VALUES (%s, %s, %s, NOW(), 0)
            ON DUPLICATE KEY UPDATE message = %s, created_at = NOW(), is_read = 0
        """, (bid_id, vendor_id, decision_message, decision_message))

        mydb.commit()

    cursor.close()
    mydb.close()

    return redirect(url_for('adminbids')) 













upload_folder = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'static', 'uploads')
if not os.path.exists(upload_folder):
    os.makedirs(upload_folder)

app.config['UPLOAD_FOLDER'] = upload_folder
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

# Function to check allowed file extensions
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/download_pdf/<int:tender_id>')
def download_pdf(tender_id):
    # Fetch tender from DB
    mydb = mysql.connector.connect(
         host="localhost", user="root", password="", database="company"
    )
    cursor = mydb.cursor()
    cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
    row = cursor.fetchone()
    if not row:
        cursor.close()
        mydb.close()
        return "Tender not found", 404

    columns = [col[0] for col in cursor.description]
    tender = dict(zip(columns, row))
    cursor.close()
    mydb.close()

    # Set up PDF buffer
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, leftMargin=50, rightMargin=50, topMargin=50, bottomMargin=50)

    # Define styles
    styles = getSampleStyleSheet()
    title_style = styles["Heading1"]
    title_style.textColor = colors.HexColor("#102b3f")
    
    justify_style = ParagraphStyle(
        name='Justify',
        parent=styles['Normal'],
        fontName="Helvetica",
        fontSize=11,
        leading=16,
        alignment=TA_JUSTIFY,
        textColor=colors.black,
    )

    content = []

    # Logo
    logo_path = os.path.join("static", "logo1.png")
    if os.path.exists(logo_path):
        img = Image(logo_path, width=40, height=40)
        content.append(img)
        content.append(Spacer(1, 12))

    # Header
    content.append(Paragraph("TenderSphere", title_style))
    content.append(Spacer(1, 12))
    content.append(Paragraph("Tender Details ", styles["Heading2"]))
    content.append(Spacer(1, 20))

    # Fields
    labels = {
        "title": "Title",
        "description": "Description",
        "start_date": "Start Date",
        "end_date": "End Date",
        "budget": "Budget",
        "department": "Department",
        "qualification": "Qualification",
        "additional_info": "Additional Info",
        "long_description": "Long Description"
    }

    for key, label in labels.items():
        value = tender.get(key)
        if not value:
            continue
        content.append(Paragraph(f"<b>{label}:</b>", styles["Normal"]))
        content.append(Paragraph(str(value), justify_style))
        content.append(Spacer(1, 12))

    # Build PDF
    doc.build(content)
    buffer.seek(0)

    return send_file(buffer, as_attachment=True, download_name="tender_details.pdf", mimetype='application/pdf')






@app.route('/admindetail1', methods=['GET', 'POST'])
def admindetail1():
    tender = None
    message = request.args.get('message')

    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        enddate = request.form.get('enddate')
        amount = request.form.get('amount')
        Sqft = request.form.get('Sqft')
        location = request.form.get('location')
        deadline = request.form.get('deadline')
        qualification = request.form.get('qualification')
        additional_info = request.form.get('additional_info')
        bid_history = request.form.get('bid_history')
        long_description = request.form.get('long_description')

        images = [request.files.get(f'image{i}') for i in range(1, 4)]
        image_filenames = []

        for img in images:
            if img and img.filename:
                image_filename = secure_filename(img.filename)
                img.save(os.path.join(app.config['UPLOAD_FOLDER'], image_filename))
                image_filenames.append(image_filename)
            else:
                image_filenames.append(None)

        if 'id' in request.form:
            # Update Tender
            tender_id = request.form.get('id')

            cursor.execute("SELECT image1, image2, image3 FROM tenders WHERE id = %s", (tender_id,))
            row = cursor.fetchone()
            for i in range(3):
                if image_filenames[i] is None:
                    image_filenames[i] = row[i]

            try:
                sql = """
                    UPDATE tenders SET
                        title=%s, description=%s, end_date=%s, amount=%s, deadline=%s,
                        image1=%s, image2=%s, image3=%s, sqft=%s, location=%s,
                        qualification=%s, additional_info=%s, bid_history=%s, long_description=%s
                    WHERE id=%s
                """
                cursor.execute(sql, (
                    title, description, enddate, amount, deadline,
                    image_filenames[0], image_filenames[1], image_filenames[2],
                    Sqft, location, qualification, additional_info, bid_history, long_description,
                    tender_id
                ))
                mydb.commit()
                cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
                tender = cursor.fetchone()
                generate_tender_pdf(tender)
                return redirect(url_for('adminadd_tenders', message='Tender updated successfully!'))
            except Exception as e:
                return f"Error updating tender: {e}"

        else:
            # Insert Tender
            try:
                sql = """
                    INSERT INTO tenders (
                        title, description, end_date, amount, status, bid_winner_id,
                        deadline, image1, image2, image3, sqft, location,
                        qualification, additional_info, bid_history, long_description
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (
                    title, description, enddate, amount, 'Open', None,
                    deadline, image_filenames[0], image_filenames[1], image_filenames[2],
                    Sqft, location, qualification, additional_info, bid_history, long_description
                ))
                mydb.commit()
                tender_id = cursor.lastrowid
                cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
                tender = cursor.fetchone()
                generate_tender_pdf(tender)
                return redirect(url_for('adminadd_tenders', message='Tender added successfully!'))
            except Exception as e:
                return f"Error adding tender: {e}"

    elif request.method == 'GET':
        tender_id = request.args.get('id')
        if tender_id:
            cursor.execute("SELECT * FROM tenders WHERE id = %s", (tender_id,))
            tender = cursor.fetchone()

    cursor.close()
    mydb.close()
    return render_template('admindetail1.html', tender=tender, message=message)












@app.route('/admindashboard')
def admindashboard():
    # Connect to the database
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()

    # Query the count of tenders
    cursor.execute("SELECT COUNT(*) FROM tenders")
    total_tenders = cursor.fetchone()[0]

    # Query the count of bids
    cursor.execute("SELECT COUNT(*) FROM bids")
    total_bids = cursor.fetchone()[0]

    # Query the count of users
    cursor.execute("SELECT COUNT(*) FROM user")
    total_users = cursor.fetchone()[0]

    # Close cursor and db connection
    cursor.close()
    mydb.close()

    # Render the template and pass the counts to it
    return render_template('admindashboard.html', 
                           total_tenders=total_tenders, 
                           total_bids=total_bids, 
                           total_users=total_users)






@app.route('/admin_qna')
def admin_qna():
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()
    
    # Get questions with tender title
    cursor.execute("""
        SELECT qa.id, qa.tender_id, t.title, qa.user_id, qa.question, qa.answer, qa.status, qa.created_at
        FROM tender_qa qa
        JOIN tenders t ON qa.tender_id = t.id
        ORDER BY qa.created_at DESC
    """)
    qna_data = cursor.fetchall()
    mydb.close()
    
    return render_template("admin_qna.html", qna=qna_data)



# Route to handle admin's answer to the question
@app.route('/answer_question', methods=['POST'])
def answer_question():
    question_id = request.form.get('question_id')
    answer = request.form.get('answer')
    
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="company")
    cursor = mydb.cursor()
    
    # Update question with the admin's answer
    cursor.execute("""
        UPDATE tender_qa
        SET answer = %s, status = 'answered', answered_at = NOW(), is_notified = FALSE
        WHERE id = %s
    """, (answer, question_id))
    
    mydb.commit()
    mydb.close()

    return redirect('/admin_qna')











if __name__=='__main__':
	app.run(debug=True)
    