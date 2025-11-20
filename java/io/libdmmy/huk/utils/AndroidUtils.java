package io.libdmmy.huk.utils;

import android.app.KeyguardManager;
import android.content.Context;

public class AndroidUtils {
	public static KeyguardManager keyguardManager(Context ctx) {
		return ((KeyguardManager) ctx.getSystemService(Context.KEYGUARD_SERVICE));
	}
}
