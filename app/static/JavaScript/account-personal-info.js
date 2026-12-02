/**
 * account-personal-info.js
 * 対応: app/templates/account/personal-info.html
 */
(function ($) {
    'use strict';

    $(function () {
        initCloseButton();
        initPostcodeSearch();
        initFormValidation();
    });

    function initCloseButton() {
        var $closeBtn = $('#close-btn-personal');
        if ($closeBtn.length === 0) return;
        $closeBtn.on('click', function () {
            window.location.href = '/opening';
        });
    }

    function initPostcodeSearch() {
        var $searchBtn = $('#search-postcode-btn');
        var $postCodeInput = $('#post-code');
        if ($searchBtn.length === 0 || $postCodeInput.length === 0) return;

        $searchBtn.on('click', function () {
            if ($.trim($postCodeInput.val() || '') === '') {
                $postCodeInput.trigger('focus');
            }
        });
    }

    function initFormValidation() {
        var $form = $('.personal-form');
        var $nextBtn = $('#personal-next-btn');
        if ($form.length === 0 || $nextBtn.length === 0) return;

        var $requiredInputs = $form.find('[required]');

        function updateButtonState() {
            var isValid = true;
            $requiredInputs.each(function () {
                if ($.trim($(this).val() || '') === '') {
                    isValid = false;
                    return false;
                }
                return true;
            });
            $nextBtn.prop('disabled', !isValid).css({
                cursor: isValid ? 'pointer' : 'not-allowed',
                backgroundColor: isValid ? '#64e25e' : '#d4d4d4',
            });
        }

        $requiredInputs.on('input change', updateButtonState);

        $form.on('submit', function (e) {
            if ($nextBtn.prop('disabled')) {
                e.preventDefault();
            }
        });

        updateButtonState();
    }
})(jQuery);
