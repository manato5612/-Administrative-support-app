/**
 * account-first-login-welcome.js
 * 対応: app/templates/account/first-login-welcome.html
 */
(function ($) {
    'use strict';

    $(function () {
        var $registerBtn = $('#first-login-register-btn');
        if ($registerBtn.length === 0) return;
        $registerBtn.on('click', function () {
            window.location.href = '/personal-info';
        });
    });
})(jQuery);
