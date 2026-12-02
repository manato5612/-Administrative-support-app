/**
 * main-opening.js
 * 対応: app/templates/main/opening.html
 * オープニング・ランディング画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initOpeningSlides();
    });

    function initOpeningSlides() {
        var $texts = $('#text-area h3');
        var $naviItems = $('#navi-items .line');
        var $heroBgs = $('.opening-hero__bg');
        var intervalMs = 10000;
        var currentIndex = 0;
        var timerId = null;

        if ($texts.length === 0 || $naviItems.length === 0) return;

        function showSlide(index) {
            currentIndex = index % $texts.length;
            $texts.each(function (i) {
                $(this).toggleClass('is-active', i === currentIndex);
            });
            $naviItems.each(function (i) {
                $(this).toggleClass('active', i === currentIndex);
            });
            if ($heroBgs.length > 0) {
                $heroBgs.each(function (i) {
                    $(this).toggleClass('is-active', i === currentIndex);
                });
            }
        }

        function startAutoSlide() {
            if (timerId) {
                clearInterval(timerId);
            }
            timerId = setInterval(function () {
                showSlide(currentIndex + 1);
            }, intervalMs);
        }

        showSlide(0);
        startAutoSlide();

        $naviItems.each(function (index) {
            $(this).on('click', function () {
                showSlide(index);
                startAutoSlide();
            });
        });
    }
})(jQuery);
