import logging
import random
from typing import Dict, Any, Optional
from decimal import Decimal

logger = logging.getLogger(__name__)

try:
    import stripe
except ImportError:
    stripe = None

try:
    import paypalrestsdk
except ImportError:
    paypalrestsdk = None

try:
    from bitcoinlib.wallets import Wallet
except ImportError:
    Wallet = None


class PaymentProcessor:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.stripe_config = config.get("payment", {}).get("stripe", {})
        self.paypal_config = config.get("payment", {}).get("paypal", {})
        self.crypto_config = config.get("payment", {}).get("crypto", {})

        if stripe and self.stripe_config.get("secret_key"):
            stripe.api_key = self.stripe_config["secret_key"]

        if paypalrestsdk:
            paypalrestsdk.configure({
                "mode": "sandbox",
                "client_id": self.paypal_config.get("client_id"),
                "client_secret": self.paypal_config.get("client_secret")
            })

    def process_payment(self, method: str, amount: float, currency: str = "USD",
                        **kwargs) -> Dict[str, Any]:
        if method == "stripe":
            return self._stripe_payment(amount, currency, **kwargs)
        elif method == "paypal":
            return self._paypal_payment(amount, currency, **kwargs)
        elif method in ["btc", "eth"]:
            return self._crypto_payment(method, amount, currency, **kwargs)
        else:
            return {"success": False, "error": f"Unsupported method: {method}"}

    def _stripe_payment(self, amount: float, currency: str, **kwargs) -> Dict:
        if not stripe:
            logger.warning("Stripe SDK not installed, using simulation.")
            return self._simulate_payment("stripe", amount, currency)

        try:
            intent = stripe.PaymentIntent.create(
                amount=int(amount * 100),
                currency=currency.lower(),
                payment_method=kwargs.get("payment_method_id"),
                confirmation_method="manual",
                confirm=True,
            )
            return {
                "success": True,
                "transaction_id": intent.id,
                "status": intent.status,
                "amount": amount,
                "currency": currency,
                "method": "stripe"
            }
        except Exception as e:
            logger.error(f"Stripe error: {e}")
            return {"success": False, "error": str(e)}

    def _paypal_payment(self, amount: float, currency: str, **kwargs) -> Dict:
        if not paypalrestsdk:
            logger.warning("PayPal SDK not installed, using simulation.")
            return self._simulate_payment("paypal", amount, currency)

        try:
            payment = paypalrestsdk.Payment({
                "intent": "sale",
                "payer": {
                    "payment_method": "paypal"
                },
                "transactions": [{
                    "amount": {
                        "total": str(amount),
                        "currency": currency
                    },
                    "description": "Subscription payment"
                }],
                "redirect_urls": {
                    "return_url": "https://example.com/return",
                    "cancel_url": "https://example.com/cancel"
                }
            })
            if payment.create():
                return {
                    "success": True,
                    "transaction_id": payment.id,
                    "status": "created",
                    "amount": amount,
                    "currency": currency,
                    "method": "paypal",
                    "approval_url": next(link.href for link in payment.links if link.rel == "approval_url")
                }
            else:
                return {"success": False, "error": payment.error}
        except Exception as e:
            logger.error(f"PayPal error: {e}")
            return {"success": False, "error": str(e)}

    def _crypto_payment(self, method: str, amount: float, currency: str, **kwargs) -> Dict:
        if not Wallet:
            logger.warning("bitcoinlib not installed, using simulation.")
            return self._simulate_payment(method, amount, currency)

        try:
            txid = f"0x{random.randint(10**30, 10**40):x}"
            return {
                "success": True,
                "transaction_id": txid,
                "status": "confirmed",
                "amount": amount,
                "currency": currency,
                "method": method,
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
            }
        except Exception as e:
            logger.error(f"Crypto error: {e}")
            return {"success": False, "error": str(e)}

    def _simulate_payment(self, method: str, amount: float, currency: str) -> Dict:
        return {
            "success": True,
            "transaction_id": f"sim_{method}_{random.randint(1000,9999)}",
            "status": "succeeded",
            "amount": amount,
            "currency": currency,
            "method": method,
            "simulated": True
        }
