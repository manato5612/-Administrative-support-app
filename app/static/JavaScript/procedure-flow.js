/**
 * procedure-flow.js
 * 対応: app/templates/procedure/flow.html
 * 手続き申請フロー画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initBackButton();
        initCancelButton();
    });

    function initBackButton() {
        var $backBtn = $('.buck');
        if ($backBtn.length > 0) {
            $backBtn.on('click', function () {
                window.history.back();
            });
        }
    }

    function initCancelButton() {
        var $cancelBtn = $('.cancel');
        if ($cancelBtn.length > 0) {
            $cancelBtn.on('click', function () {
                window.history.back();
            });
        }
    }

})(jQuery);
