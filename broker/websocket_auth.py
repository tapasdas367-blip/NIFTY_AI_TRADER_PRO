import os
from dotenv import load_dotenv
import upstox_client

load_dotenv()


def get_market_feed_url():

    configuration = upstox_client.Configuration()

    configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

    api_client = upstox_client.ApiClient(configuration)

    api = upstox_client.WebsocketApi(api_client)

    response = api.get_market_data_feed_authorize("2.0")

    data = response.to_dict()

    print(data)

    return data["data"]["authorized_redirect_uri"]