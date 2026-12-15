use crawlora_cbssports::{CbssportsNewsParams, Client, ModelPublicnewsNewsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.cbssports.news(Default::default()).await?;
    let data: ModelPublicnewsNewsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
