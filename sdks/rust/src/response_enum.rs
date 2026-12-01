use std::borrow::Cow;

use serde::Deserialize;

#[derive(Deserialize)]
pub(crate) struct EnumText<'a>(#[serde(borrow)] pub(crate) Cow<'a, str>);

macro_rules! response_enum {
    ($(#[$attribute:meta])* $name:ident {
        $($(#[$variant_attribute:meta])* $variant:ident => $text:literal,)*
        _ => $unknown:ident
    }) => {
        $(#[$attribute])*
        #[derive(Clone, Copy, Debug, PartialEq, Eq, Hash, serde::Serialize)]
        #[non_exhaustive]
        pub enum $name {
            $($(#[$variant_attribute])* #[serde(rename = $text)] $variant,)*
            #[serde(rename = "unknown")]
            $unknown,
        }

        impl $name {
            #[must_use]
            pub fn as_str(self) -> &'static str {
                match self {
                    $(Self::$variant => $text,)*
                    Self::$unknown => "unknown",
                }
            }
        }

        impl<'de> serde::Deserialize<'de> for $name {
            fn deserialize<D: serde::Deserializer<'de>>(deserializer: D) -> Result<Self, D::Error> {
                #[derive(serde::Deserialize)]
                #[serde(field_identifier)]
                enum WireValue {
                    $(#[serde(rename = $text)] $variant,)*
                    #[serde(other)]
                    $unknown,
                }

                let text = $crate::response_enum::EnumText::deserialize(deserializer)?;
                let value = WireValue::deserialize(serde::de::value::StrDeserializer::<D::Error>::new(&text.0))?;
                Ok(match value {
                    $(WireValue::$variant => Self::$variant,)*
                    WireValue::$unknown => Self::$unknown,
                })
            }
        }
    };
}

pub(crate) use response_enum;
