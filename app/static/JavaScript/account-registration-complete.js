/**
 * account-registration-complete.js
 * 対応: app/templates/account/new-account-registration-complete.html
 */
(function ($) {
    'use strict';

    $(function () {
        var $homeBtn = $('#rcomp-home-btn');
        if ($homeBtn.length === 0) return;
        $homeBtn.on('click', function () {
            window.location.href = '/';
        });
    });
})(jQuery);
