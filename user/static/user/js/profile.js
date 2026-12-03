(function () {
    'use strict';

    // Tablar: Posts / Reels / Reposts / Tagged
    var tabs = document.querySelectorAll('.tab');
    var panels = document.querySelectorAll('.tab-panel');

    tabs.forEach(function (tab) {
        tab.addEventListener('click', function () {
            var name = tab.dataset.tab;
            tabs.forEach(function (t) { t.classList.toggle('active', t === tab); });
            panels.forEach(function (p) { p.classList.toggle('active', p.dataset.panel === name); });
        });
    });

    // Toast xabar
    var toast = document.getElementById('toast');
    var toastTimer;
    function showToast(text) {
        if (!toast) return;
        toast.textContent = text;
        toast.classList.add('show');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 2000);
    }

    // Profilni ulashish: sahifa havolasini nusxalash
    document.querySelectorAll('.js-share').forEach(function (btn) {
        btn.addEventListener('click', function () {
            var url = window.location.href;
            if (navigator.share) {
                navigator.share({ title: document.title, url: url }).catch(function () {});
            } else if (navigator.clipboard) {
                navigator.clipboard.writeText(url)
                    .then(function () { showToast('Havola nusxalandi'); })
                    .catch(function () { showToast('Nusxalab bo\'lmadi'); });
            }
        });
    });
    // Profilni tahrirlash: API ga PATCH so‘rov yuborish
    var modal = document.getElementById('edit-modal');
    var form = document.getElementById('edit-form');
 
    document.querySelectorAll('.js-edit').forEach(function (btn) {
        btn.onclick = function () { modal.classList.add('show'); };
    });
    document.querySelector('.js-close').onclick = function () {
        modal.classList.remove('show');
    };
 
    form.onsubmit = function (e) {
        e.preventDefault();
        fetch(form.dataset.api, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': form.csrfmiddlewaretoken.value
            },
            body: JSON.stringify({
                first_name: form.first_name.value,
                last_name: form.last_name.value
            })
        }).then(function (r) {
            if (r.ok) { location.reload(); }
            else { alert('Saqlab bo‘lmadi'); }
        });
    };

})();
