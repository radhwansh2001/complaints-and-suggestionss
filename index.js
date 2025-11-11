document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('.form1');

    form.addEventListener('submit', function (e) {
        // تحقق من الحقول المطلوبة
        const name = document.getElementById('name').value.trim();
        const email = document.getElementById('email').value.trim();
        const message = document.getElementById('message').value.trim();
        const college = document.getElementById('college').value;
        const department = document.getElementById('department').value;
        const role = document.getElementById('role').value;

        if (!name || !email || !message || !college || !department || !role) {
            alert('يرجى تعبئة جميع الحقول المطلوبة.');
            e.preventDefault();
            return;
        }

        // تحقق من صيغة البريد الإلكتروني
        const emailPattern = /@gmail.com$/;
        if (!emailPattern.test(email)) {
            alert('يرجى إدخال بريد إلكتروني صحيح.');
            e.preventDefault();
            return;
        }

        // تحقق من حجم الصورة والفيديو (اختياري)
        const imageInput = document.getElementById('image-upload');
        const videoInput = document.getElementById('video-upload');
        if (imageInput.files[0] && imageInput.files[0].size > 5 * 1024 * 1024) {
            alert('حجم الصورة يجب أن لا يتجاوز 5 ميجابايت.');
            e.preventDefault();
            return;
        }
        if (videoInput.files[0] && videoInput.files[0].size > 20 * 1024 * 1024) {
            alert('حجم الفيديو يجب أن لا يتجاوز 20 ميجابايت.');
            e.preventDefault();
            return;
        }
    });
});