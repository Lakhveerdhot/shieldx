INFRASTRUCTURE_SIGNATURES = {

    "Cloudflare": [
        "cf-ray",
        "cf-cache-status",
        "server: cloudflare"
    ],

    "Akamai": [
        "akamaighost",
        "x-akamai",
        "akamai"
    ],

    "Fastly": [
        "fastly",
        "x-served-by",
        "x-cache"
    ],

    "Amazon Web Services": [
        "awsalb",
        "awselb",
        "amazons3",
        "x-amz-"
    ]
}