/**
 * account-new-account.js
 * 対応: app/templates/account/new-account.html
 * アカウント登録画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initPasswordToggle();
        initProgressBar();
        initAccountForm();
        initBasicInfoState();
        initPostalCodeLookup();
        initNextButtonState();
        lockPasswordRowHeights();
    });

    function initPasswordToggle() {
        $('.toggle-password').each(function () {
            var $btn = $(this);
            var targetId = $btn.attr('data-target');
            var $input = targetId ? $('#' + targetId) : $();
            if ($input.length === 0) return;

            function syncIconState() {
                var isVisible = $input.attr('type') === 'text';
                $btn.toggleClass('is-visible', isVisible);
                $btn.attr('aria-label', isVisible ? 'パスワードを隠す' : 'パスワードを表示');
            }

            $btn.on('click', function () {
                $input.attr('type', $input.attr('type') === 'password' ? 'text' : 'password');
                syncIconState();
            });

            syncIconState();
        });
    }

    // パスワード行の高さを固定してトグル時のレイアウト崩れを防ぐ
    function lockPasswordRowHeights() {
        $('.password-wrapper').each(function () {
            var $wrapper = $(this);
            var current = $wrapper.css('min-height');
            if (current && current !== '0px') return;
            var h = $wrapper.outerHeight();
            if (h > 0) {
                $wrapper.css('min-height', h + 'px');
            }
        });
    }

    function initProgressBar() {
        var $progressFill = $('#progress-fill');
        if ($progressFill.length > 0) {
            // TODO: ステップに応じて進捗を更新
            $progressFill.css('width', '33%');
        }
    }

    function initAccountForm() {
        var $form = $('#account-form');
        if ($form.length === 0) return;

        var $alertArea = $('#alert-area');
        var $alertConfirmBtn = $('#alert-confirm-btn');
        var $alertDescription = $('#alert-description');
        var $emailInput = $('#email');
        var $passwordInput = $('#password');
        var $passwordConfirmInput = $('#password-confirm');

        // ブラウザ標準ポップアップではなく画面内アラートで統一する
        $form.attr('novalidate', 'novalidate');

        function showAlert(messages) {
            if ($alertArea.length === 0) return;
            if ($alertDescription.length > 0) {
                $alertDescription.html(messages.join('<br>'));
            }
            $alertArea.addClass('is-open');
        }

        function hideAlert() {
            if ($alertArea.length === 0) return;
            $alertArea.removeClass('is-open');
        }

        if ($alertConfirmBtn.length > 0) {
            $alertConfirmBtn.on('click', function () {
                hideAlert();
                if ($.trim($emailInput.val() || '') === '') {
                    $emailInput.trigger('focus');
                    return;
                }
                if ($.trim($passwordInput.val() || '') === '') {
                    $passwordInput.trigger('focus');
                    return;
                }
                if ($passwordConfirmInput.length > 0) {
                    $passwordConfirmInput.trigger('focus');
                }
            });
        }

        $emailInput.add($passwordInput).add($passwordConfirmInput).on('input', hideAlert);

        $form.on('submit', function (e) {
            var messages = [];

            if ($emailInput.length > 0) {
                var emailValue = $.trim($emailInput.val() || '');
                if (emailValue === '') {
                    messages.push('メールアドレスを入力してください。');
                } else {
                    var emailEl = $emailInput.get(0);
                    if (emailEl && !emailEl.checkValidity()) {
                        messages.push('メールアドレスの形式が正しくありません。');
                    }
                }
            }

            if ($.trim($passwordInput.val() || '') === '') {
                messages.push('パスワードを入力してください。');
            }
            if ($.trim($passwordConfirmInput.val() || '') === '') {
                messages.push('パスワード(確認)を入力してください。');
            }
            if (
                $.trim($passwordInput.val() || '') !== '' &&
                $.trim($passwordConfirmInput.val() || '') !== '' &&
                String($passwordInput.val()) !== String($passwordConfirmInput.val())
            ) {
                messages.push('パスワードが一致しません。正しく入力してください。');
            }

            if (messages.length > 0) {
                e.preventDefault();
                showAlert(messages);
            }
            // 確認画面へPOST送信
        });
    }

    // 基本情報の入力有無でスタイルを切り替える
    function initBasicInfoState() {
        var $section = $('#basic-info-section');
        if ($section.length === 0) {
            $section = $('#personal-basic-info-section');
        }
        if ($section.length === 0) return;

        var $inputs = $section.find('input[type="text"], input[type="password"], input[type="email"], input[type="tel"], select');
        if ($inputs.length === 0) return;

        var isPersonalInfo = $section.attr('id') === 'personal-basic-info-section';

        function getRow($input) {
            return isPersonalInfo
                ? $input.closest('.personal-form-group-item')
                : $input.closest('.form-email, .form-password, .form-password-confirm');
        }

        function syncRowClass($input) {
            var $row = getRow($input);
            if ($row.length === 0) return;
            $row.toggleClass('is-filled', $.trim($input.val() || '') !== '');
        }

        $inputs.each(function () {
            var $input = $(this);
            $input.on('focus', function () {
                getRow($input).addClass('is-filled');
            });
            $input.on('blur input change', function () {
                syncRowClass($input);
            });
            syncRowClass($input);
        });

        setTimeout(function () {
            $inputs.each(function () {
                syncRowClass($(this));
            });
        }, 50);
    }

    function initNextButtonState() {
        var $nextButton = $('#next-btn');
        if ($nextButton.length === 0) return;

        var isPersonalInfoPage = $('body').hasClass('personal-info-page');
        var requiredIds = isPersonalInfoPage
            ? [
                'last-name',
                'first-name',
                'last-name-kana',
                'first-name-kana',
                'phone-number',
                'birth-date',
                'gender',
                'postal-code',
                'prefecture',
                'address-line',
            ]
            : ['email', 'password', 'password-confirm'];

        var $requiredInputs = $();
        $.each(requiredIds, function (_, id) {
            var $input = $('#' + id);
            if ($input.length > 0) {
                $requiredInputs = $requiredInputs.add($input);
            }
        });
        if ($requiredInputs.length === 0) return;

        function syncNextButtonState() {
            var allFilled = true;
            $requiredInputs.each(function () {
                if ($.trim($(this).val() || '') === '') {
                    allFilled = false;
                    return false;
                }
                return true;
            });
            $nextButton.prop('disabled', !allFilled).toggleClass('is-enabled', allFilled);
        }

        $requiredInputs.on('input change blur', syncNextButtonState);
        syncNextButtonState();
        setTimeout(syncNextButtonState, 50);
    }

    // 郵便番号から住所候補を取得し、都道府県と住所欄へ反映する
    function initPostalCodeLookup() {
        var $postalInput = $('#postal-code');
        var $prefectureSelect = $('#prefecture');
        var $addressInput = $('#address-line');
        var $searchBtn = $('#postal-search-btn');
        var $searchContainer = $('.personal-postal-search-container');

        if ($postalInput.length === 0 || $prefectureSelect.length === 0 || $addressInput.length === 0) return;

        var lastRequestedZip = '';

        function normalizeZipCode(value) {
            return String(value || '').replace(/\D/g, '');
        }

        function ensurePrefectureOption(prefectureName) {
            if (!prefectureName) return;
            var hasOption = false;
            $prefectureSelect.find('option').each(function () {
                if ($(this).val() === prefectureName) {
                    hasOption = true;
                    return false;
                }
                return true;
            });
            if (!hasOption) {
                $('<option/>', { value: prefectureName, text: prefectureName }).appendTo($prefectureSelect);
            }
        }

        function applyAddress(result) {
            var prefectureName = result.address1 || '';
            var city = result.address2 || '';
            var town = result.address3 || '';
            if (prefectureName) {
                ensurePrefectureOption(prefectureName);
                $prefectureSelect.val(prefectureName).trigger('change');
            }
            var fullAddress = $.grep([city, town], function (part) {
                return part && $.trim(part) !== '';
            }).join('');
            $addressInput.val(fullAddress).trigger('input');
        }

        function lookup(forceRequest) {
            var zipCode = normalizeZipCode($postalInput.val());
            if (zipCode.length !== 7) return;
            if (!forceRequest && zipCode === lastRequestedZip) return;
            lastRequestedZip = zipCode;

            $.ajax({
                url: 'https://zipcloud.ibsnet.co.jp/api/search',
                method: 'GET',
                dataType: 'json',
                data: { zipcode: zipCode },
            }).done(function (payload) {
                if (!payload || !$.isArray(payload.results) || payload.results.length === 0) return;
                applyAddress(payload.results[0]);
            }).fail(function (error) {
                // ネットワークやAPIエラー時は入力継続を優先
                console.error('Postal code lookup failed:', error);
            });
        }

        function syncSearchButtonState() {
            if ($searchBtn.length === 0) return;
            var zipCode = normalizeZipCode($postalInput.val());
            var isEnabled = zipCode.length === 7;
            $searchBtn.prop('disabled', !isEnabled).toggleClass('is-enabled', isEnabled);
            if ($searchContainer.length > 0) {
                $searchContainer.toggleClass('is-enabled', isEnabled);
            }
        }

        $postalInput.on('input', syncSearchButtonState);
        if ($searchBtn.length > 0) {
            $searchBtn.on('click', function () {
                if ($searchBtn.prop('disabled')) return;
                lookup(true);
            });
        }
        syncSearchButtonState();
    }
})(jQuery);
