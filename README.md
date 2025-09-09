# ERPNext iPay Payment Integration

This Frappe app provides a custom payment integration for ERPNext using the iPay payment aggregator, specifically designed for Niger with XOF/FCFA currency support.

## Features

- **iPay Payment Gateway Integration**: Complete integration with iPay payment aggregator
- **XOF/FCFA Currency Support**: Native support for West African CFA Franc
- **Webhook & Callback Handling**: Secure webhook processing for payment notifications
- **Mobile Money Support**: Support for mobile money payments popular in West Africa
- **Bank Transfer Support**: Traditional bank transfer payment methods
- **Frappe Architecture**: Follows Frappe's standard payment integration pattern

## Installation

1. **Install the app in your Frappe/ERPNext instance:**
   ```bash
   bench get-app https://github.com/your-username/erpnextapp
   bench install-app erpnextapp
   ```

2. **Migrate the database:**
   ```bash
   bench migrate
   ```

3. **Restart your bench:**
   ```bash
   bench restart
   ```

## Configuration

### 1. Configure iPay Settings

1. Go to **Setup > Integrations > iPay Settings**
2. Fill in the required fields:
   - **Merchant ID**: Your iPay merchant ID
   - **API Key**: Your iPay API key
   - **API Secret**: Your iPay API secret
   - **Webhook Secret**: Secret for webhook verification
   - **API URL**: iPay production API URL
   - **Test API URL**: iPay test API URL (for testing)

### 2. Configure Supported Currencies

1. In the iPay Settings, add supported currencies
2. Ensure **XOF** is included for Niger
3. Set **XOF** as the default currency

### 3. Configure URLs

Update the following URLs with your domain:
- **Webhook URL**: `https://your-domain.com/api/method/erpnextapp.payments.ipay.webhook`
- **Callback URL**: `https://your-domain.com/api/method/erpnextapp.payments.ipay.callback`
- **Success URL**: `https://your-domain.com/payment-success`
- **Failure URL**: `https://your-domain.com/payment-failure`

### 4. Enable the Payment Gateway

1. Go to **Setup > Integrations > Payment Gateway**
2. Find "iPay" and enable it
3. Set it as the default payment gateway if needed

## Usage

### Creating Payment Requests

1. Create a **Sales Invoice** in ERPNext
2. Submit the invoice
3. Click **Create Payment Request**
4. Select **iPay** as the payment gateway
5. The system will generate a payment URL for iPay

### Payment Flow

1. **Customer clicks payment link** → Redirected to iPay payment page
2. **Customer completes payment** → iPay processes the payment
3. **iPay sends webhook** → ERPNext receives payment notification
4. **Payment Entry created** → Invoice marked as paid
5. **Customer redirected** → Success or failure page

## API Endpoints

### Webhook Endpoint
- **URL**: `/api/method/erpnextapp.payments.ipay.webhook`
- **Method**: POST
- **Purpose**: Receives payment notifications from iPay

### Callback Endpoint
- **URL**: `/api/method/erpnextapp.payments.ipay.callback`
- **Method**: GET/POST
- **Purpose**: Handles customer redirects after payment

## Security Features

- **HMAC Signature Verification**: All webhooks are verified using HMAC signatures
- **API Key Authentication**: Secure API communication with iPay
- **Input Validation**: Comprehensive validation of all payment data
- **Error Logging**: Detailed logging of all payment transactions

## Supported Payment Methods

- Mobile Money (MTN, Orange, Moov)
- Bank Transfer
- Credit Card
- Debit Card

## Currency Support

- **Primary**: XOF (West African CFA Franc)
- **Extensible**: Support for additional currencies can be added

## Testing

1. Enable **Test Mode** in iPay Settings
2. Use test API credentials provided by iPay
3. Create test payment requests
4. Verify webhook and callback functionality

## Troubleshooting

### Common Issues

1. **Payment URL not generated**
   - Check API credentials
   - Verify currency is supported
   - Check API connection

2. **Webhook not received**
   - Verify webhook URL is accessible
   - Check webhook secret configuration
   - Review server logs

3. **Payment not marked as paid**
   - Check webhook processing
   - Verify payment entry creation
   - Review payment gateway logs

### Logs

- **Payment Gateway Logs**: Track all payment transactions
- **Error Logs**: Detailed error information in Frappe logs
- **Webhook Logs**: Webhook processing logs

## Development

### Project Structure

```
erpnextapp/
├── erpnextapp/
│   ├── doctype/
│   │   ├── ipay_settings/
│   │   ├── supported_currency/
│   │   └── payment_gateway_log/
│   ├── payments/
│   │   └── ipay/
│   │       ├── ipay_settings.py
│   │       ├── webhook.py
│   │       └── callback.py
│   ├── install/
│   └── hooks.py
├── setup.py
└── requirements.txt
```

### Adding New Features

1. Follow Frappe's development guidelines
2. Update DocTypes as needed
3. Add proper validation and error handling
4. Update documentation

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review Frappe documentation
3. Contact iPay support for API-related issues
4. Create an issue in this repository

## License

MIT License - see LICENSE file for details

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

---

**Note**: This integration is specifically designed for iPay payment aggregator in Niger. For other payment gateways or regions, you may need to modify the API endpoints and payment methods accordingly.
