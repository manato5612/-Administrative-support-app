/**
 * account-id-verification.js
 * 対応: app/templates/account/id-verification.html
 */
(function ($) {
    'use strict';

    $(function () {
        initNavigation();
        initForm();
    });

    function initNavigation() {
        var $backBtn = $('#id-back-btn');
        var $closeBtn = $('#id-close-btn');

        if ($backBtn.length > 0) {
            $backBtn.on('click', function () {
                window.history.back();
            });
        }
        if ($closeBtn.length > 0) {
            $closeBtn.on('click', function () {
                window.location.href = '/opening';
            });
        }
    }

    function initForm() {
        var $nextBtn = $('#id-next-btn');
        var $uploadInputs = $('.id-upload-card__file');
        var $docTypeInputs = $('input[name="doc_type"]');
        var $sectionTitle = $('.id-section-title');
        var $frontSampleImage = $('#id-front-sample-image');
        var $backSampleImage = $('#id-back-sample-image');
        var $frontUploadCard = $frontSampleImage.closest('.id-upload-card');
        var $backUploadCard = $backSampleImage.closest('.id-upload-card');
        var $frontUploadedCard = $('#id-front-uploaded-card');
        var $backUploadedCard = $('#id-back-uploaded-card');
        var $frontUploadedImage = $('#id-front-uploaded-image');
        var $backUploadedImage = $('#id-back-uploaded-image');
        var $cancelButtons = $('.id-uploaded-card__cancel');

        if ($nextBtn.length === 0 || $uploadInputs.length === 0) return;

        var $frontInput = $uploadInputs.eq(0);
        var $backInput = $uploadInputs.eq(1);
        var requiresBackImage = true;
        var STORAGE_KEYS = {
            frontImage: 'idVerification.frontImage',
            backImage: 'idVerification.backImage',
            docType: 'idVerification.docType',
        };

        $frontInput.on('change', function () {
            var frontEl = $frontInput.get(0);
            $frontInput.toggleClass('is-selected', !!(frontEl && frontEl.files && frontEl.files.length > 0));
            syncUploadCardState($frontInput, $frontUploadCard, $frontUploadedCard, $frontUploadedImage);
            persistSelectedImage($frontInput, STORAGE_KEYS.frontImage);
            updateNextState();
        });

        if ($backInput.length > 0) {
            $backInput.on('change', function () {
                var backEl = $backInput.get(0);
                $backInput.toggleClass('is-selected', !!(backEl && backEl.files && backEl.files.length > 0));
                syncUploadCardState($backInput, $backUploadCard, $backUploadedCard, $backUploadedImage);
                persistSelectedImage($backInput, STORAGE_KEYS.backImage);
                updateNextState();
            });
        }

        $cancelButtons.on('click', function () {
            var targetInputId = $(this).data('targetInput');
            if (!targetInputId) return;
            var $targetInput = $('#' + targetInputId);
            if ($targetInput.length === 0) return;

            $targetInput.val('').removeClass('is-selected');

            if ($targetInput.is($frontInput)) {
                syncUploadCardState($frontInput, $frontUploadCard, $frontUploadedCard, $frontUploadedImage);
                removeStoredValue(STORAGE_KEYS.frontImage);
            } else if ($backInput.length > 0 && $targetInput.is($backInput)) {
                syncUploadCardState($backInput, $backUploadCard, $backUploadedCard, $backUploadedImage);
                removeStoredValue(STORAGE_KEYS.backImage);
            }
            updateNextState();
        });

        if ($docTypeInputs.length > 0 && $frontSampleImage.length > 0 && $backSampleImage.length > 0) {
            $docTypeInputs.on('change', function () {
                var $input = $(this);
                if (!$input.prop('checked')) return;
                persistDocType($input.val());
                updateSectionTitle($input);
                updateSampleImages($input);
            });

            var $selectedDocType = $('input[name="doc_type"]:checked').first();
            if ($selectedDocType.length > 0) {
                persistDocType($selectedDocType.val());
                updateSectionTitle($selectedDocType);
                updateSampleImages($selectedDocType);
            }
        }

        function updateNextState() {
            var frontEl = $frontInput.get(0);
            var backEl = $backInput.get(0);
            var frontRegistered = !!(frontEl && frontEl.files && frontEl.files.length > 0);
            var backRegistered = !!(backEl && backEl.files && backEl.files.length > 0);
            var enabled = frontRegistered && (!requiresBackImage || backRegistered);

            $nextBtn.prop('disabled', !enabled).css({
                cursor: enabled ? 'pointer' : 'not-allowed',
                backgroundColor: enabled ? '#64e25e' : '#d4d4d4',
            });
        }

        function updateSampleImages($selectedInput) {
            var frontSrc = $selectedInput.data('frontSrc');
            var backSrc = $selectedInput.data('backSrc');
            var backEl = $backInput.get(0);
            var hasBackFile = !!(backEl && backEl.files && backEl.files.length > 0);

            requiresBackImage = !!backSrc;
            if ($backUploadCard.length > 0) {
                $backUploadCard.prop('hidden', !requiresBackImage);
            }
            if ($backUploadedCard.length > 0) {
                $backUploadedCard.prop('hidden', !requiresBackImage || !hasBackFile);
            }

            if (frontSrc) $frontSampleImage.attr('src', frontSrc);
            if (requiresBackImage && backSrc) $backSampleImage.attr('src', backSrc);
            updateNextState();
        }

        function updateSectionTitle($selectedInput) {
            if ($sectionTitle.length === 0) return;
            var labelText = $.trim($selectedInput.closest('label').text());
            if (labelText) {
                $sectionTitle.text(labelText);
            }
        }

        function syncUploadCardState($fileInput, $uploadCard, $uploadedCard, $uploadedImage) {
            if ($uploadCard.length === 0 || $uploadedCard.length === 0 || $uploadedImage.length === 0) return;
            var fileEl = $fileInput.get(0);
            var hasFile = !!(fileEl && fileEl.files && fileEl.files.length > 0);
            $uploadCard.prop('hidden', hasFile);
            $uploadedCard.prop('hidden', !hasFile);

            if (hasFile) {
                $uploadedImage.attr('src', URL.createObjectURL(fileEl.files[0]));
            } else {
                $uploadedImage.removeAttr('src');
            }
        }

        function persistSelectedImage($fileInput, storageKey) {
            var fileEl = $fileInput.get(0);
            if (!(fileEl && fileEl.files && fileEl.files.length > 0)) {
                removeStoredValue(storageKey);
                return;
            }
            var reader = new FileReader();
            reader.onload = function (event) {
                if (event && event.target && event.target.result) {
                    safeSetItem(storageKey, event.target.result);
                }
            };
            reader.readAsDataURL(fileEl.files[0]);
        }

        function persistDocType(value) {
            if (!value) return;
            safeSetItem(STORAGE_KEYS.docType, value);
        }

        function safeSetItem(key, value) {
            try {
                window.sessionStorage.setItem(key, value);
            } catch (error) {
                console.error('Failed to access sessionStorage:', error);
            }
        }

        function removeStoredValue(key) {
            try {
                window.sessionStorage.removeItem(key);
            } catch (error) {
                console.error('Failed to access sessionStorage:', error);
            }
        }
    }
})(jQuery);
