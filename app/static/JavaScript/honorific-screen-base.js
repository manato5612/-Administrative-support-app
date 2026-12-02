/**
 * honorific-screen-base.js
 * 対応: app/templates/honorific/screen-base.html
 * 画面共通のヘッダーボタン制御
 */
(function ($) {
    'use strict';

    $(function () {
        initScreenNavigation();
        initAlertDialog();
    });

    function initScreenNavigation() {
        var $backBtn = $('#back-btn-navi');
        var $closeBtn = $('#close-btn-navi');

        if ($backBtn.length > 0) {
            $backBtn.on('click', function () {
                window.history.back();
            });
        }

        if ($closeBtn.length > 0) {
            $closeBtn.on('click', function () {
                var closeUrl = $('body').attr('data-close-url') || '/opening';
                window.location.href = closeUrl;
            });
        }
    }

    function initAlertDialog() {
        var $alertArea = $('#alert-area');
        var $alertConfirmBtn = $('#alert-confirm-btn');
        if ($alertArea.length === 0 || $alertConfirmBtn.length === 0) return;

        $alertConfirmBtn.on('click', function () {
            $alertArea.removeClass('is-open');
        });
    }
})(jQuery);
